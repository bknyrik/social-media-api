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
        self.hashtag = hashtag_sample()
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

    def test_hashtag_retrieve(self) -> None:
        HASHTAG_DETAIL_URL = get_hashtag_detail_url(pk=self.hashtag.pk)
        response = self.client.get(HASHTAG_DETAIL_URL)
        serializer = HashtagSerializer(self.hashtag)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(serializer.data, response.data)

    def test_hashtag_actions_authentication_required(self) -> None:
        HASHTAG_DETAIL_URL = get_hashtag_detail_url(pk=self.hashtag.pk)
        actions_methods_urls = (
            ("create", self.client.post, HASHTAG_LIST_URL,),
            ("update", self.client.put, HASHTAG_DETAIL_URL),
            ("partial_update", self.client.put, HASHTAG_DETAIL_URL),
            ("destroy", self.client.put, HASHTAG_DETAIL_URL),
        )

        for action, method, url in actions_methods_urls:
            with self.subTest(action):
                response = method(url)
                self.assertEqual(
                    response.status_code,
                    status.HTTP_401_UNAUTHORIZED
                )


class AuthenticatedHashtagApiTests(APITestCase):

    def setUp(self) -> None:
        self.user = User.objects.create_user(
            email="user@social.media",
            password="userpass12345"
        )
        self.client.force_authenticate(user=self.user)

    def test_hashtag_actions_is_forbidden(self) -> None:
        HASHTAG_DETAIL_URL = get_hashtag_detail_url(pk=1)
        actions_methods_urls = (
            ("create", self.client.post, HASHTAG_LIST_URL),
            ("update", self.client.put, HASHTAG_DETAIL_URL),
            ("partial_update", self.client.patch, HASHTAG_DETAIL_URL),
            ("destroy", self.client.delete, HASHTAG_DETAIL_URL)
        )

        for action, method, url in actions_methods_urls:
            with self.subTest(action):
                response = method(url)
                self.assertEqual(
                    response.status_code,
                    status.HTTP_403_FORBIDDEN
                )


class AdminHashtagApiTests(APITestCase):

    def setUp(self) -> None:
        self.admin_user = User.objects.create_user(
            email="admin@social.media",
            password="userpass12345",
            is_staff=True
        )
        self.client.force_authenticate(user=self.admin_user)
        self.hashtag = hashtag_sample()
        self.HASHTAG_DETAIL_URL = get_hashtag_detail_url(pk=self.hashtag.pk)

    def test_hashtag_create_is_created(self) -> None:
        data = {"name": "another-hashtag"}
        response = self.client.post(HASHTAG_LIST_URL, data=data)
        serializer = HashtagSerializer(Hashtag.objects.get(name=data["name"]))

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(serializer.data, response.data)

    def test_hashtag_update_and_partial_update_is_ok(self) -> None:
        data = {"name": "updated-hashtag"}
        methods = (self.client.put, self.client.patch)

        for method in methods:
            response = method(self.HASHTAG_DETAIL_URL, data=data)
            serializer = HashtagSerializer(self.hashtag)

            self.hashtag.refresh_from_db()

            self.assertEqual(response.status_code, status.HTTP_200_OK)
            self.assertEqual(serializer.data, response.data)

    def test_hashtag_destroy_has_no_content(self) -> None:
        response = self.client.delete(self.HASHTAG_DETAIL_URL)

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertNotIn(self.hashtag, Hashtag.objects.all())

    def test_hashtag_actions_has_bad_request(self) -> None:
        HASHTAG_DETAIL_URL = get_hashtag_detail_url(pk=self.hashtag.pk)

        actions_methods_urls_data = (
            (
                "create",
                self.client.post,
                HASHTAG_LIST_URL,
                {"name": self.hashtag.name}
            ),
            (
                "update",
                self.client.put,
                HASHTAG_DETAIL_URL,
                {"name": ""}
            ),
            (
                "partial_update",
                self.client.patch,
                HASHTAG_DETAIL_URL,
                {"name": "test-hashtag-"}
            )
        )

        for action, method, url, data in actions_methods_urls_data:
            with self.subTest(action):
                response = method(url, data=data)
                self.assertEqual(
                    response.status_code,
                    status.HTTP_400_BAD_REQUEST
                )
