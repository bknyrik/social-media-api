from django.contrib.auth import get_user_model
from django.shortcuts import reverse
from rest_framework import status

from content.tests.base import BaseAPITestCase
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


class UnauthenticatedHashtagApiTests(BaseAPITestCase):

    def setUp(self) -> None:
        hashtag_sample()
        hashtag_sample(name="another-hashtag-sample")

    def test_hashtag_list(self) -> None:
        self.assertActionList(
            url=HASHTAG_LIST_URL,
            queryset=Hashtag.objects.all(),
            serializer_class=HashtagSerializer
        )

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
        hashtag = Hashtag.objects.first()
        self.assertActionRetrieve(
            url=get_hashtag_detail_url(pk=hashtag.pk),
            object_=hashtag,
            serializer_class=HashtagSerializer
        )

    def test_hashtag_method_authentication_required(self) -> None:
        HASHTAG_DETAIL_URL = get_hashtag_detail_url(
            pk=Hashtag.objects.first().pk
        )
        methods_urls = (
            ("post", HASHTAG_LIST_URL,),
            ("put", HASHTAG_DETAIL_URL),
            ("patch", HASHTAG_DETAIL_URL),
            ("delete", HASHTAG_DETAIL_URL),
        )
        self.assertStatusOfMethods(
            methods_urls=methods_urls,
            expected_status=status.HTTP_401_UNAUTHORIZED
        )


class AuthenticatedHashtagApiTests(BaseAPITestCase):

    def setUp(self) -> None:
        self.user = User.objects.create_user(
            email="user@social.media",
            password="userpass12345"
        )
        self.client.force_authenticate(user=self.user)

    def test_hashtag_method_is_forbidden(self) -> None:
        HASHTAG_DETAIL_URL = get_hashtag_detail_url(pk=1)
        methods_urls = (
            ("post", HASHTAG_LIST_URL),
            ("put", HASHTAG_DETAIL_URL),
            ("patch", HASHTAG_DETAIL_URL),
            ("delete", HASHTAG_DETAIL_URL),
        )
        self.assertStatusOfMethods(
            methods_urls=methods_urls,
            expected_status=status.HTTP_403_FORBIDDEN
        )


class AdminHashtagApiTests(BaseAPITestCase):

    def setUp(self) -> None:
        self.admin_user = User.objects.create_user(
            email="admin@social.media",
            password="userpass12345",
            is_staff=True
        )
        self.client.force_authenticate(user=self.admin_user)
        self.hashtag = hashtag_sample()

    def test_hashtag_create_is_created(self) -> None:
        data = {"name": "test-hashtag"}

        self.assertStatusAndResponseResult(
            methods=("post", ),
            urls=(HASHTAG_LIST_URL, ),
            data=(data,),
            expected_statuses=(status.HTTP_201_CREATED,),
            model_type=Hashtag,
            serializer_class=HashtagSerializer
        )

    def test_hashtag_update_and_partial_update_is_ok(self) -> None:
        data = {"name": "updated-hashtag"}
        HASHTAG_DETAIL_URL = get_hashtag_detail_url(pk=self.hashtag.pk)

        self.assertStatusAndResponseResult(
            methods=("put", "patch"),
            urls=(HASHTAG_DETAIL_URL, ) * 2,
            data=(data, ) * 2,
            model_type=Hashtag,
            serializer_class=HashtagSerializer,
            expected_statuses=(status.HTTP_200_OK, status.HTTP_200_OK)
        )

    def test_hashtag_destroy_has_no_content(self) -> None:
        HASHTAG_DETAIL_URL = get_hashtag_detail_url(pk=self.hashtag.pk)

        self.assertActionDestroy(
            url=HASHTAG_DETAIL_URL,
            object_=self.hashtag,
            model_type=Hashtag
        )
