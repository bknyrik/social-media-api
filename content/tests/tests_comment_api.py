from django.contrib.auth import get_user_model
from django.shortcuts import reverse
from rest_framework.test import APITestCase
from rest_framework import status

from content.tests.tests_profile_api import profile_sample
from content.models import Comment, Post
from content.serializers import (
    CommentListRetrieveSerializer,
    CommentSerializer
)


User = get_user_model()


COMMENT_LIST_URL = reverse("content:comment-list")


def get_comment_detail_url(pk: int) -> str:
    return reverse("content:comment-detail", kwargs={"pk": pk})


def comment_sample(**kwargs) -> Comment:
    defaults = {
        "content": "Sample content",
    }
    defaults.update(kwargs)
    return Comment.objects.create(**defaults)


class UnauthenticatedCommentApiTests(APITestCase):

    def setUp(self) -> None:
        self.user = User.objects.create_user(
            email="user@social.media",
            password="userpass12345"
        )
        self.profile = profile_sample(user_id=self.user.pk)
        self.post = Post.objects.create(
            title="Test title",
            content="Test content",
            profile_id=self.profile.pk
        )
        self.comment_1 = comment_sample(
            post_id=self.post.pk,
            profile_id=self.profile.pk
        )
        comment_sample(
            post_id=self.post.pk,
            profile_id=self.profile.pk
        )
        self.COMMENT_DETAIL_URL = get_comment_detail_url(pk=self.comment_1.pk)

    def test_comment_list(self) -> None:
        response = self.client.get(COMMENT_LIST_URL)
        serializer = CommentListRetrieveSerializer(
            Comment.objects.all(),
            many=True
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(serializer.data, response.data["results"])

    def test_comment_list_filter_by_post(self) -> None:
        post_2 = Post.objects.create(
            title="Another title",
            content="Another content",
            profile_id=self.profile.pk
        )
        comment_2 = comment_sample(
            post_id=post_2.pk,
            profile_id=self.profile.pk
        )
        response = self.client.get(
            COMMENT_LIST_URL,
            query_params={"post": self.post.pk}
        )
        serializer_1 = CommentListRetrieveSerializer(self.comment_1)
        serializer_2 = CommentListRetrieveSerializer(comment_2)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn(serializer_1.data, response.data["results"])
        self.assertNotIn(serializer_2.data, response.data["results"])

    def test_comment_retrieve(self) -> None:
        response = self.client.get(self.COMMENT_DETAIL_URL)
        serializer = CommentListRetrieveSerializer(self.comment_1)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(serializer.data, response.data)

    def test_comment_actions_authentication_required(self) -> None:
        actions_methods = (
            ("update", self.client.put),
            ("partial_update", self.client.patch),
            ("destroy", self.client.delete),
        )

        with self.subTest("create"):
            response = self.client.post(COMMENT_LIST_URL)
            self.assertEqual(
                response.status_code,
                status.HTTP_401_UNAUTHORIZED
            )

        for action, method in actions_methods:
            with self.subTest(action):
                response = method(self.COMMENT_DETAIL_URL)
                self.assertEqual(
                    response.status_code,
                    status.HTTP_401_UNAUTHORIZED
                )


class AuthenticatedWithoutProfileCommentApiTests(APITestCase):

    def setUp(self) -> None:
        self.user = User.objects.create(
            email="user@social.media",
            password="userpass12345"
        )
        self.client.force_authenticate(user=self.user)

    def test_comment_actions_is_forbidden(self) -> None:
        COMMENT_DETAIL_URL = get_comment_detail_url(pk=1)
        actions_methods = (
            ("update", self.client.put),
            ("partial_update", self.client.patch),
            ("destroy", self.client.delete),
        )

        with self.subTest("create"):
            response = self.client.post(COMMENT_LIST_URL)
            self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

        for action, method in actions_methods:
            with self.subTest(action):
                response = method(COMMENT_DETAIL_URL)
                self.assertEqual(
                    response.status_code,
                    status.HTTP_403_FORBIDDEN
                )


class AuthenticatedWithProfileCommentApiTests(APITestCase):

    def setUp(self) -> None:
        self.user = User.objects.create(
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
        self.comment = comment_sample(
            profile_id=self.profile.pk,
            post_id=self.post.pk
        )
        self.COMMENT_DETAIL_URL = get_comment_detail_url(pk=self.comment.pk)

    def test_comment_create(self) -> None:
        data = {
            "content": "Test content",
            "post": self.post.pk,
            "profile": self.profile.pk
        }
        response = self.client.post(COMMENT_LIST_URL, data=data)
        comment = Comment.objects.get(**data)
        serializer = CommentSerializer(comment)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(serializer.data, response.data)

    def test_comment_update(self) -> None:
        data = {
            "content": "Another content",
            "post": self.post.pk,
        }
        response = self.client.put(self.COMMENT_DETAIL_URL, data=data)
        serializer = CommentSerializer(self.comment)

        self.comment.refresh_from_db()

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(serializer.data, response.data)

    def test_comment_partial_update(self) -> None:
        data = {"content": "Partially updated content"}
        response = self.client.patch(self.COMMENT_DETAIL_URL, data=data)
        serializer = CommentSerializer(self.comment)

        self.comment.refresh_from_db()

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(serializer.data, response.data)

    def test_comment_destroy(self) -> None:
        response = self.client.delete(self.COMMENT_DETAIL_URL)

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertNotIn(self.comment, Comment.objects.all())

    def test_comment_actions_has_bad_request(self) -> None:
        create_data = {"content": "Test content"}
        update_data = {
            "content": "Another content",
            "post": 999,
            "profile": self.profile.pk
        }
        partial_update_data = {"content": ""}

        actions_methods_data = (
            ("create", self.client.post, create_data),
            ("update", self.client.put, update_data),
            ("partial_update", self.client.patch, partial_update_data),
        )

        for action, method, data in actions_methods_data:
            with self.subTest(action):
                if action == "create":
                    url = COMMENT_LIST_URL
                else:
                    url = self.COMMENT_DETAIL_URL

                response = method(url, data=data)
                self.assertEqual(
                    response.status_code,
                    status.HTTP_400_BAD_REQUEST
                )
