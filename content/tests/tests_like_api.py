from django.shortcuts import reverse
from rest_framework.test import APITestCase
from rest_framework import status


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
