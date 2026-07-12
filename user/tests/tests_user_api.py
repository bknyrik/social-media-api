from django.shortcuts import reverse
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status

from user.serializers import UserSerializer


User = get_user_model()


USER_REGISTER_URL = reverse("user:user-register")
USER_MANAGE_URL = reverse("user:user-manage")


class UnauthenticatedUserApiTests(APITestCase):

    def test_user_register_is_created(self) -> None:
        data = {
            "email": "user@social.media",
            "password": "userpass12345"
        }
        response = self.client.post(USER_REGISTER_URL, data=data)
        user = User.objects.get(email=data["email"])
        serializer = UserSerializer(user)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(serializer.data, response.data)
        self.assertTrue(user.check_password(data["password"]))

    def test_user_register_has_bad_request(self) -> None:
        data = {
            "email": "not an email",
            "password": "  "
        }
        response = self.client.post(USER_REGISTER_URL, data=data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_user_manage_retrieve_authentication_required(self) -> None:
        response = self.client.get(USER_MANAGE_URL)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_user_manage_update_authentication_required(self) -> None:
        response = self.client.put(USER_MANAGE_URL)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_user_manage_partial_update_authentication_required(self) -> None:
        response = self.client.patch(USER_MANAGE_URL)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)


class AuthenticatedUserApiTests(APITestCase):

    def setUp(self) -> None:
        self.user = User.objects.create_user(
            email="user@social.media",
            password="userpass12345"
        )
        self.client.force_authenticate(user=self.user)

    def test_user_register_is_forbidden(self) -> None:
        response = self.client.post(USER_REGISTER_URL)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_user_manage_retrieve_is_ok(self) -> None:
        response = self.client.get(USER_MANAGE_URL)
        serializer = UserSerializer(self.user)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(serializer.data, response.data)

    def test_user_manage_update_is_ok(self) -> None:
        data = {
            "email": "user@socialmedia.com",
            "password": "password12345"
        }
        response = self.client.put(USER_MANAGE_URL, data=data)
        serializer = UserSerializer(self.user)

        self.user.refresh_from_db()

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(serializer.data, response.data)

    def test_user_manage_update_has_bad_request(self) -> None:
        data = {
            "email": "updateduser@social.media",
            "password": ""
        }
        response = self.client.put(USER_MANAGE_URL, data=data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_user_manage_partial_update_is_ok(self) -> None:
        data = {
            "password": "updated_password1234"
        }
        response = self.client.patch(USER_MANAGE_URL, data=data)

        self.user.refresh_from_db()

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(self.user.check_password(data["password"]))

    def test_user_manage_partial_update_has_bad_request(self) -> None:
        data = {
            "email": "not an email"
        }
        response = self.client.patch(USER_MANAGE_URL, data=data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_user_manage_destroy_not_allowed(self) -> None:
        response = self.client.delete(USER_MANAGE_URL)
        self.assertEqual(
            response.status_code,
            status.HTTP_405_METHOD_NOT_ALLOWED
        )
