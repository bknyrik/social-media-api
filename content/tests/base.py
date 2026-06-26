from django.db.models import Model, QuerySet
from rest_framework.serializers import ModelSerializer
from rest_framework import status
from rest_framework.test import APITestCase


class BaseAPITestCase(APITestCase):

    def assertActionList(
        self,
        url: str,
        queryset: QuerySet[Model],
        serializer_class: type[ModelSerializer]
    ) -> None:
        response = self.client.get(url)
        serializer = serializer_class(queryset, many=True)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(serializer.data, response.data["results"])

    def assertActionRetrieve(
        self,
        url: str,
        object_: Model,
        serializer_class: type[ModelSerializer]
    ) -> None:
        response = self.client.get(url)
        serializer = serializer_class(object_)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(serializer.data, response.data)

    def assertStatusOfMethods(
        self,
        methods_urls: tuple[tuple[str, str], ...],
        expected_status: int
    ) -> None:
        for method_name, url in methods_urls:
            with self.subTest(method_name):
                response = getattr(self.client, method_name)(url)
                self.assertEqual(response.status_code, expected_status)
