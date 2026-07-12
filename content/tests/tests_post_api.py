from datetime import datetime

from django.contrib.auth import get_user_model
from django.shortcuts import reverse
from rest_framework.test import APITestCase
from rest_framework import status

from content.tests.tests_profile_api import profile_sample
from content.tests.tests_hashtag_api import hashtag_sample
from content.models import Post, Like
from content.serializers import (
    PostListRetrieveSerializer,
    PostSerializer,
    PostUpdateSerializer
)


User = get_user_model()


POST_LIST_URL = reverse("content:post-list")


def get_post_detail_url(pk: int) -> str:
    return reverse("content:post-detail", kwargs={"pk": pk})


def post_sample(**kwargs) -> Post:
    defaults = {
        "title": "Title sample",
        "content": "Content sample",
    }
    defaults.update(kwargs)
    return Post.objects.create(**defaults)


class UnauthenticatedPostApiTests(APITestCase):

    def setUp(self) -> None:
        self.user = User.objects.create_user(
            email="user@social.media",
            password="userpass12345"
        )
        self.profile = profile_sample(user_id=self.user.pk)
        self.post_1 = post_sample(profile_id=self.profile.pk)
        self.post_2 = post_sample(
            title="Another title",
            profile_id=self.profile.pk,
            creation_date=datetime(2026, 7, 1)
        )
        self.hashtag = hashtag_sample()
        self.post_1.hashtags.add(self.hashtag)
        self.POST_DETAIL_URL = get_post_detail_url(pk=self.post_1.pk)

    def test_post_list(self) -> None:
        response = self.client.get(POST_LIST_URL)
        serializer = PostListRetrieveSerializer(Post.objects.all(), many=True)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(serializer.data, response.data["results"])

    def test_post_list_filter_by_title(self) -> None:
        response = self.client.get(
            POST_LIST_URL,
            query_params={"title": "another"}
        )
        serializer_1 = PostListRetrieveSerializer(self.post_1)
        serializer_2 = PostListRetrieveSerializer(self.post_2)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertNotIn(serializer_1.data, response.data["results"])
        self.assertIn(serializer_2.data, response.data["results"])

    def test_post_list_filter_by_creation_date(self) -> None:
        response = self.client.get(
            POST_LIST_URL,
            query_params={"creation_date": "2026-7-1"}
        )
        serializer_1 = PostListRetrieveSerializer(self.post_1)
        serializer_2 = PostListRetrieveSerializer(self.post_2)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertNotIn(serializer_1.data, response.data["results"])
        self.assertIn(serializer_2.data, response.data["results"])

    def test_post_list_filter_by_hashtags(self) -> None:
        response = self.client.get(
            POST_LIST_URL,
            query_params={"hashtags": (self.hashtag.pk,)}
        )
        serializer_1 = PostListRetrieveSerializer(self.post_1)
        serializer_2 = PostListRetrieveSerializer(self.post_2)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn(serializer_1.data, response.data["results"])
        self.assertNotIn(serializer_2.data, response.data["results"])

    def test_post_retrieve(self) -> None:
        response = self.client.get(self.POST_DETAIL_URL)
        serializer = PostListRetrieveSerializer(self.post_1)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(serializer.data, response.data)

    def test_post_actions_authentication_required(self) -> None:
        actions_methods_urls = (
            ("create", self.client.post, POST_LIST_URL),
            ("update", self.client.patch, self.POST_DETAIL_URL),
            ("partial_update", self.client.put, self.POST_DETAIL_URL),
            ("destroy", self.client.delete, self.POST_DETAIL_URL),
        )

        for action, method, url in actions_methods_urls:
            with self.subTest(action):
                response = method(url)
                self.assertEqual(
                    response.status_code,
                    status.HTTP_401_UNAUTHORIZED
                )


class AuthenticatedWithoutProfilePostApiTests(APITestCase):

    def setUp(self) -> None:
        self.user = User.objects.create_user(
            email="user@social.media",
            password="userpass12345"
        )
        self.client.force_authenticate(user=self.user)

    def test_post_actions_is_forbidden(self) -> None:
        POST_DETAIL_URL = get_post_detail_url(pk=1)
        actions_methods = (
            ("create", self.client.post),
            ("update", self.client.put),
            ("partial_update", self.client.patch),
            ("create", self.client.delete),
        )

        for action, method in actions_methods:
            with self.subTest(action):
                url = POST_LIST_URL if action == "create" else POST_DETAIL_URL
                response = method(url)
                self.assertEqual(
                    response.status_code,
                    status.HTTP_403_FORBIDDEN
                )


class AuthenticatedWithProfilePostApiTests(APITestCase):

    def setUp(self) -> None:
        self.user = User.objects.create_user(
            email="user@social.media",
            password="userpass12345"
        )
        self.client.force_authenticate(user=self.user)
        self.profile = profile_sample(user_id=self.user.pk)
        self.post = post_sample(profile_id=self.profile.pk)
        self.POST_DETAIL_URL = get_post_detail_url(pk=self.post.pk)

        user2 = User.objects.create_user(
            email="user2@social.media",
            password="userpass12345"
        )
        profile_2 = profile_sample(
            username="userprofile2",
            user_id=user2.pk
        )
        self.profile.followings.add(profile_2)
        self.post_2 = post_sample(profile_id=profile_2.pk)

    def test_post_list_filter_by_followings(self) -> None:
        response = self.client.get(
            POST_LIST_URL,
            query_params={"followings": True}
        )
        serializer_1 = PostListRetrieveSerializer(self.post)
        serializer_2 = PostListRetrieveSerializer(self.post_2)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertNotIn(serializer_1.data, response.data["results"])
        self.assertIn(serializer_2.data, response.data["results"])

    def test_post_list_filter_by_current_user(self) -> None:
        response = self.client.get(
            POST_LIST_URL,
            query_params={"by_current_user": True}
        )
        serializer_1 = PostListRetrieveSerializer(self.post)
        serializer_2 = PostListRetrieveSerializer(self.post_2)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn(serializer_1.data, response.data["results"])
        self.assertNotIn(serializer_2.data, response.data["results"])

    def test_post_list_filter_by_liked_by_current_user(self) -> None:
        Like.objects.create(
            post_id=self.post.pk,
            profile_id=self.profile.pk
        )
        response = self.client.get(
            POST_LIST_URL,
            query_params={"liked_by_current_user": True}
        )
        serializer_1 = PostListRetrieveSerializer(self.post)
        serializer_2 = PostListRetrieveSerializer(self.post_2)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn(serializer_1.data, response.data["results"])
        self.assertNotIn(serializer_2.data, response.data["results"])

    def test_post_create(self) -> None:
        data = {
            "title": "Test title",
            "content": "Test content"
        }
        response = self.client.post(POST_LIST_URL, data=data)
        post = Post.objects.get(**data)
        serializer = PostSerializer(post)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(serializer.data, response.data)

    def test_post_update(self) -> None:
        hashtag = hashtag_sample()
        data = {
            "title": "Another title",
            "content": "Another content",
            "hashtags": (hashtag.pk,)
        }
        response = self.client.put(self.POST_DETAIL_URL, data=data)
        serializer = PostUpdateSerializer(self.post)

        self.post.refresh_from_db()

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(serializer.data, response.data)

    def test_post_partial_update(self) -> None:
        data = {"content": "Partially updated content."}
        response = self.client.patch(self.POST_DETAIL_URL, data=data)
        serializer = PostUpdateSerializer(self.post)

        self.post.refresh_from_db()

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(serializer.data, response.data)

    def test_post_destroy(self) -> None:
        response = self.client.delete(self.POST_DETAIL_URL)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertNotIn(self.post, Post.objects.all())

    def test_post_action_has_bad_request(self) -> None:
        create_data = {
            "title": "test title",
            "content": "test content",
            "hashtags": (999,)
        }
        update_data = {
            "title": "",
            "content": "test content"
        }
        partial_update_data = {
            "image": "not an image"
        }
        actions_methods_data = (
            ("create", self.client.post, create_data),
            ("update", self.client.put, update_data),
            ("partial_update", self.client.patch, partial_update_data),
        )

        for action, method, data in actions_methods_data:
            with self.subTest(action):
                url = (
                    POST_LIST_URL if action == "create"
                    else self.POST_DETAIL_URL
                )
                response = method(url, data=data)
                self.assertEqual(
                    response.status_code,
                    status.HTTP_400_BAD_REQUEST
                )
