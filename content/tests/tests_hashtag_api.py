from django.shortcuts import reverse
from rest_framework.test import APITestCase
from rest_framework import status


HASHTAG_LIST_URL = reverse("content:hashtag-list")


class UnauthenticatedHashtagApiTests(APITestCase):

    def test_hashtag_list_authentication_required(self) -> None:
        response = self.client.get(HASHTAG_LIST_URL)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_hashtag_create_authentication_required(self) -> None:
        response = self.client.post(HASHTAG_LIST_URL)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
