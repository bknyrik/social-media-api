from django.contrib.auth import get_user_model
from django.shortcuts import reverse
from rest_framework.test import APITestCase
from rest_framework import status

from content.models import Hashtag
from content.serializers import HashtagSerializer


User = get_user_model()


HASHTAG_LIST_URL = reverse("content:hashtag-list")


def get_hashtag_detail_url(pk: int) -> str:
    return reverse("content:hashtag-detail", kwargs={"pk": pk})


def hashtag_sample(**kwargs) -> Hashtag:
    defaults = {
        "name": "hashtag-sample",
    }
    defaults.update(kwargs)
    return Hashtag.objects.create(**defaults)


class UnauthenticatedHashtagApiTests(APITestCase):

    def setUp(self) -> None:
        hashtag_sample()
        hashtag_sample(name="another-hashtag-sample")

    def test_hashtag_list(self) -> None:
        response = self.client.get(HASHTAG_LIST_URL)
        serializer = HashtagSerializer(Hashtag.objects.all(), many=True)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(serializer.data, response.data["results"])

    def test_hashtag_list_is_paginated(self) -> None:
        response = self.client.get(
            HASHTAG_LIST_URL,
            query_params={"page_size": 1}
        )
        serializer_1 = HashtagSerializer(Hashtag.objects.first())
        serializer_2 = HashtagSerializer(Hashtag.objects.last())

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn(serializer_1.data, response.data["results"])
        self.assertNotIn(serializer_2.data, response.data["results"])

    def test_hashtag_create_authentication_required(self) -> None:
        response = self.client.post(HASHTAG_LIST_URL)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_hashtag_retrieve(self) -> None:
        hashtag = Hashtag.objects.first()
        url = get_hashtag_detail_url(pk=hashtag.pk)
        response = self.client.get(url)
        serializer = HashtagSerializer(hashtag)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(serializer.data, response.data)

    def test_hashtag_method_authentication_required(self) -> None:
        HASHTAG_DETAIL_URL = get_hashtag_detail_url(
            pk=Hashtag.objects.first().pk
        )
        methods_urls = (
            (self.client.post, HASHTAG_LIST_URL,),
            (self.client.put, HASHTAG_DETAIL_URL),
            (self.client.patch, HASHTAG_DETAIL_URL),
            (self.client.delete, HASHTAG_DETAIL_URL),
        )

        for method, url in methods_urls:
            with self.subTest(f"{method.__name__}"):
                response = method(url)
                self.assertEqual(
                    response.status_code,
                    status.HTTP_401_UNAUTHORIZED
                )

    def test_hashtag_update_authentication_required(self) -> None:
        url = get_hashtag_detail_url(pk=999)
        response = self.client.put(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_hashtag_partial_update_authentication_required(self) -> None:
        url = get_hashtag_detail_url(pk=999)
        response = self.client.patch(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_hashtag_destroy_authentication_required(self) -> None:
        url = get_hashtag_detail_url(pk=999)
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)


class AuthenticatedHashtagApiTests(APITestCase):

    def setUp(self) -> None:
        self.user = User.objects.create_user(
            email="user@social.media",
            password="userpass12345"
        )
        self.client.force_authenticate(user=self.user)
