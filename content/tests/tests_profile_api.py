import datetime

from django.shortcuts import reverse
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status

from content.models import Profile
from content.serializers import (
    ProfileSerializer,
    ProfileListRetrieveSerializer
)


User = get_user_model()


PROFILE_LIST_URL = reverse("content:profile-list")
MANAGE_USER_PROFILE_URL = reverse("content:user-manage-profile")


def get_profile_detail_url(pk: int) -> str:
    return reverse("content:profile-detail", kwargs={"pk": pk})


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

    def test_profile_retrieve(self) -> None:
        PROFILE_DETAIL_URL = get_profile_detail_url(pk=self.profile_1.pk)
        response = self.client.get(PROFILE_DETAIL_URL)
        serializer = ProfileListRetrieveSerializer(self.profile_1)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(serializer.data, response.data)

    def test_profile_actions_authentication_required(self) -> None:
        PROFILE_DETAIL_URL = get_profile_detail_url(pk=self.profile_1.pk)
        actions_methods = (
            ("update", self.client.put),
            ("partial_update", self.client.patch),
            ("destroy", self.client.delete),
        )

        with self.subTest("create"):
            response = self.client.post(PROFILE_LIST_URL)
            self.assertEqual(
                response.status_code,
                status.HTTP_401_UNAUTHORIZED
            )

        for action, method in actions_methods:
            with self.subTest(action):
                response = method(PROFILE_DETAIL_URL)
                self.assertEqual(
                    response.status_code,
                    status.HTTP_401_UNAUTHORIZED
                )

    def test_profile_manage_actions_authentication_required(self) -> None:
        actions_methods = (
            ("retrieve", self.client.get),
            ("update", self.client.put),
            ("partial_update", self.client.patch),
            ("destroy", self.client.delete),
        )

        for action, method in actions_methods:
            with self.subTest(action):
                response = method(MANAGE_USER_PROFILE_URL)
                self.assertEqual(
                    response.status_code,
                    status.HTTP_401_UNAUTHORIZED
                )


class AuthenticatedWithoutProfileApiTests(APITestCase):

    def setUp(self) -> None:
        self.user = User.objects.create_user(
            email="user@social.media",
            password="userpass12345"
        )
        self.client.force_authenticate(user=self.user)

    def test_profile_create_is_created(self) -> None:
        data = {
            "username": "userprofile",
            "first_name": "User",
            "last_name": "Profile",
            "gender": Profile.GenderChoices.MALE,
            "birth_date": datetime.date.today(),
        }
        response = self.client.post(PROFILE_LIST_URL, data=data)
        profile = Profile.objects.get(user__id=self.user.pk)
        serializer = ProfileSerializer(profile)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(serializer.data, response.data)

    def test_profile_create_has_bad_request(self) -> None:
        data = {
            "username": "userprofile",
            "first_name": "",
            "gender": Profile.GenderChoices.FEMALE,
            "marital_status": "NOT A STATUS"
        }
        response = self.client.post(PROFILE_LIST_URL, data=data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_profile_actions_method_not_allowed(self) -> None:
        PROFILE_DETAIL_URL = get_profile_detail_url(pk=1)
        actions_methods = (
            ("update", self.client.put),
            ("partial_update", self.client.patch),
            ("destroy", self.client.delete)
        )

        for action, method in actions_methods:
            with self.subTest(action):
                response = method(PROFILE_DETAIL_URL)
                self.assertEqual(
                    response.status_code,
                    status.HTTP_405_METHOD_NOT_ALLOWED
                )

    def test_profile_manage_actions_method_is_forbidden(self) -> None:
        actions_methods = (
            ("retrieve", self.client.get),
            ("update", self.client.put),
            ("partial_update", self.client.patch),
            ("destroy", self.client.delete),
        )

        for action, method in actions_methods:
            with self.subTest(action):
                response = method(MANAGE_USER_PROFILE_URL)
                self.assertEqual(
                    response.status_code,
                    status.HTTP_403_FORBIDDEN
                )


class AuthenticatedWithProfileApiTests(APITestCase):

    def setUp(self) -> None:
        self.user = User.objects.create_user(
            email="user@social.media",
            password="userpass12345"
        )
        self.client.force_authenticate(user=self.user)
        self.profile = profile_sample(user_id=self.user.pk)

    def test_profile_manage_update_and_partial_update_is_ok(self) -> None:
        update_data = {
            "username": "updatedprofile",
            "first_name": "Updated First",
            "last_name": "Updated Last",
            "birth_date": datetime.date.today(),
            "gender": Profile.GenderChoices.MALE,
        }
        partial_update_data = {
            "gender": Profile.GenderChoices.FEMALE,
            "marital_status": Profile.MaritalStatusChoices.DIVORCED
        }

        actions_methods_data = (
            ("update", self.client.put, update_data),
            ("partial_update", self.client.patch, partial_update_data),
        )

        for action, method, data in actions_methods_data:
            with self.subTest(action):
                response = method(MANAGE_USER_PROFILE_URL, data=data)
                serializer = ProfileSerializer(self.profile)

                self.profile.refresh_from_db()

                self.assertEqual(response.status_code, status.HTTP_200_OK)
                self.assertEqual(serializer.data, response.data)

    def test_profile_manage_update_and_partial_update_has_bad_request(self) -> None:
        update_data = {
            "username": "",
            "first_name": "Updated first",
            "last_name": "Updated last",
            "gender": Profile.GenderChoices.GENDERLESS,
            "birth_date": datetime.date.today()
        }
        partial_update_data = {
            "gender": "NOT A GENDER"
        }
        actions_methods_data = (
            ("update", self.client.put, update_data),
            ("partial_update", self.client.patch, partial_update_data),
        )

        for action, method, data in actions_methods_data:
            with self.subTest(action):
                response = method(MANAGE_USER_PROFILE_URL, data=data)
                self.assertEqual(
                    response.status_code,
                    status.HTTP_400_BAD_REQUEST
                )


    def test_profile_manage_destroy_has_no_content(self) -> None:
        response = self.client.delete(MANAGE_USER_PROFILE_URL)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertNotIn(self.profile, Profile.objects.all())

    def test_profile_create_is_forbidden(self) -> None:
        response = self.client.post(PROFILE_LIST_URL)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_profile_list_filter_by_followings(self) -> None:
        user2 = User.objects.create_user(
            email="user2@social.media",
            password="userpass12345"
        )
        profile2 = profile_sample(username="userprofile2", user_id=user2.pk)

        self.profile.followings.add(profile2)

        response = self.client.get(
            PROFILE_LIST_URL,
            query_params={"followings": True}
        )
        serializer_1 = ProfileListRetrieveSerializer(self.profile)
        serializer_2 = ProfileListRetrieveSerializer(profile2)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertNotIn(serializer_1.data, response.data["results"])
        self.assertIn(serializer_2.data, response.data["results"])

    def test_profile_list_filter_by_followers(self) -> None:
        user2 = User.objects.create_user(
            email="user2@social.media",
            password="userpass12345",
        )
        user3 = User.objects.create_user(
            email="user3@social.media",
            password="userpass12345",
        )
        profile2 = profile_sample(username="userprofile2", user_id=user2.pk)
        profile3 = profile_sample(username="userprofile3", user_id=user3.pk)

        self.profile.followings.add(profile2)
        self.profile.followers.add(profile3)

        response = self.client.get(
            PROFILE_LIST_URL,
            query_params={"followers": True}
        )
        serializer_1 = ProfileListRetrieveSerializer(self.profile)
        serializer_2 = ProfileListRetrieveSerializer(profile2)
        serializer_3 = ProfileListRetrieveSerializer(profile3)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertNotIn(serializer_1.data, response.data["results"])
        self.assertNotIn(serializer_2.data, response.data["results"])
        self.assertIn(serializer_3.data, response.data["results"])
