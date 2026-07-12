from django.contrib.auth import get_user_model
from django.shortcuts import reverse
from rest_framework.test import APITestCase
from rest_framework import status

from content.tests.tests_profile_api import profile_sample
from content.models import Post, Like
from content.serializers import LikeListSerializer, LikeSerializer


User = get_user_model()


LIKE_LIST_URL = reverse("content:like-list")


def get_like_detail_url(pk: int) -> str:
    return reverse("content:like-detail", kwargs={"pk": pk})


class UnauthenticatedLikeApiTests(APITestCase):

    def test_like_actions_authentication_required(self) -> None:
        LIKE_DETAIL_URL = get_like_detail_url(pk=1)
        actions_methods = (
            ("list", self.client.get),
            ("retrieve", self.client.get),
            ("create", self.client.post),
            ("update", self.client.put),
            ("partial_update", self.client.patch),
            ("destroy", self.client.delete),
        )

        for action, method in actions_methods:
            with self.subTest(action):
                url = (
                    LIKE_LIST_URL if action in ("list", "create")
                    else LIKE_DETAIL_URL
                )
                response = method(url)
                self.assertEqual(
                    response.status_code,
                    status.HTTP_401_UNAUTHORIZED
                )


class AuthenticatedWithoutProfileLikeApiTests(APITestCase):

    def setUp(self) -> None:
        self.user = User.objects.create_user(
            email="user@social.media",
            password="userpass12345"
        )
        self.client.force_authenticate(user=self.user)

    def test_like_actions_is_forbidden(self) -> None:
        LIKE_DETAIL_URL = get_like_detail_url(pk=1)
        actions_methods = (
            ("list", self.client.get),
            ("retrieve", self.client.get),
            ("create", self.client.post),
            ("update", self.client.put),
            ("partial_update", self.client.patch),
            ("destroy", self.client.delete),
        )

        for action, method in actions_methods:
            with self.subTest(action):
                url = (
                    LIKE_LIST_URL if action in ("list", "create")
                    else LIKE_DETAIL_URL
                )
                response = method(url)
                self.assertEqual(
                    response.status_code,
                    status.HTTP_403_FORBIDDEN
                )


class AuthenticatedWithProfileLikeApiTests(APITestCase):

    def setUp(self) -> None:
        self.user = User.objects.create_user(
            email="user@social.media",
            password="userpass12345"
        )
        self.client.force_authenticate(user=self.user)
        self.profile = profile_sample(user_id=self.user.pk)
        self.post = Post.objects.create(
            title="Title sample",
            content="Content sample",
            profile_id=self.profile.pk
        )

    def test_like_list(self) -> None:
        like = Like.objects.create(
            post_id=self.post.pk,
            profile_id=self.profile.pk
        )
        response = self.client.get(LIKE_LIST_URL)
        serializer = LikeListSerializer(like)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn(serializer.data, response.data["results"])

    def test_like_create(self) -> None:
        data = {
            "post": self.post.pk,
            "profile": self.profile.pk
        }
        response = self.client.post(LIKE_LIST_URL, data=data)
        like = Like.objects.get(
            post_id=self.post.pk,
            profile_id=self.profile.pk
        )
        serializer = LikeSerializer(like)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(serializer.data, response.data)

    def test_like_create_has_bad_request(self) -> None:
        data = {
            "post": self.post,
            "profile": self.profile
        }
        Like.objects.create(**data)
        response = self.client.post(LIKE_LIST_URL, data=data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_like_destroy(self) -> None:
        like = Like.objects.create(
            post_id=self.post.pk,
            profile_id=self.profile.pk
        )
        LIKE_DETAIL_URL = get_like_detail_url(pk=like.pk)
        response = self.client.delete(LIKE_DETAIL_URL)

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertNotIn(like, Like.objects.all())

    def test_like_actions_method_not_allowed(self) -> None:
        like = Like.objects.create(
            post_id=self.post.pk,
            profile_id=self.profile.pk
        )
        LIKE_DETAIL_URL = get_like_detail_url(pk=like.pk)
        actions_methods = (
            ("retrieve", self.client.get),
            ("update", self.client.put),
            ("partial_update", self.client.patch),
        )

        for action, method in actions_methods:
            with self.subTest(action):
                response = method(LIKE_DETAIL_URL)
                self.assertEqual(
                    response.status_code,
                    status.HTTP_405_METHOD_NOT_ALLOWED
                )
