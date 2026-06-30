import datetime

from django.shortcuts import reverse
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status

from content.models import Profile
from content.serializers import ProfileListRetrieveSerializer


User = get_user_model()


PROFILE_LIST_URL = reverse("content:profile-list")


def profile_sample(**kwargs) -> Profile:
    defaults = {
        "username": "userprofile",
        "first_name": "User",
        "last_name": "Profile",
        "birth_date": datetime.date.today()
    }
    defaults.update(kwargs)
    return Profile.objects.create(**defaults)


class UnauthenticatedProfileApiTests(APITestCase):

    def setUp(self) -> None:
        password = "userpass12345"
        user_1 = User.objects.create_user(
            email="user@social.media",
            password=password
        )
        user_2 = User.objects.create_user(
            email="user2@social.media",
            password=password
        )

        self.profile_1 = profile_sample(
            user_id=user_1.id,
            marital_status="MARRIED",
            gender="MALE",
        )
        self.profile_2 = profile_sample(
            username="anotheruserprofile",
            user_id=user_2.id,
            birth_date=datetime.date(2026, 6, 29)
        )

    def test_profile_list(self) -> None:
        response = self.client.get(PROFILE_LIST_URL)
        serializer = ProfileListRetrieveSerializer(
            Profile.objects.all(),
            many=True
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(serializer.data, response.data["results"])

    def test_profile_list_filter_by_marital_status(self) -> None:
        MARITAL_STATUS = "MARRIED"
        response = self.client.get(
            PROFILE_LIST_URL,
            query_params={"marital_status": MARITAL_STATUS}
        )
        serializer_1 = ProfileListRetrieveSerializer(
            self.profile_1
        )
        serializer_2 = ProfileListRetrieveSerializer(
            self.profile_2
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn(serializer_1.data, response.data["results"])
        self.assertNotIn(serializer_2.data, response.data["results"])

    def test_profile_list_filter_by_gender(self) -> None:
        GENDER = "MALE"
        response = self.client.get(
            PROFILE_LIST_URL,
            query_params={"gender": GENDER}
        )
        serializer_1 = ProfileListRetrieveSerializer(
            self.profile_1
        )
        serializer_2 = ProfileListRetrieveSerializer(
            self.profile_2
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn(serializer_1.data, response.data["results"])
        self.assertNotIn(serializer_2.data, response.data["results"])

    def test_profile_list_filter_by_username(self) -> None:
        USERNAME = "another"
        response = self.client.get(
            PROFILE_LIST_URL,
            query_params={"username": USERNAME}
        )
        serializer_1 = ProfileListRetrieveSerializer(
            self.profile_1,
        )
        serializer_2 = ProfileListRetrieveSerializer(
            self.profile_2
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertNotIn(serializer_1.data, response.data["results"])
        self.assertIn(serializer_2.data, response.data["results"])

    def test_profile_list_filter_by_birth_date(self) -> None:
        BIRTH_DATE = datetime.date.today()
        response = self.client.get(
            PROFILE_LIST_URL,
            query_params={"birth_date": BIRTH_DATE}
        )
        serializer_1 = ProfileListRetrieveSerializer(
            self.profile_1,
        )
        serializer_2 = ProfileListRetrieveSerializer(
            self.profile_2
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn(serializer_1.data, response.data["results"])
        self.assertNotIn(serializer_2.data, response.data["results"])


class AuthenticatedWithoutProfileApiTests(APITestCase):

    def setUp(self) -> None:
        self.user = User.objects.create_user(
            email="user@social.media",
            password="userpass12345"
        )
        self.client.force_authenticate(user=self.user)
