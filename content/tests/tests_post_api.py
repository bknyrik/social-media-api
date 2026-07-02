from django.contrib.auth import get_user_model
from django.shortcuts import reverse
from rest_framework.test import APITestCase
from rest_framework import status

from content.tests.tests_profile_api import profile_sample
from content.models import Post
from content.serializers import PostListRetrieveSerializer


User = get_user_model()


POST_LIST_URL = reverse("content:post-list")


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
        post_sample(profile_id=self.profile.pk)

    def test_post_list(self) -> None:
        response = self.client.get(POST_LIST_URL)
        serializer = PostListRetrieveSerializer(Post.objects.all(), many=True)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(serializer.data, response.data["results"])
