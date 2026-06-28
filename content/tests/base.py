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

    def assertActionDestroy(
        self,
        url: str,
        object_: Model,
        model_type: type[Model]
    ) -> None:
        response = self.client.delete(url)

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertNotIn(object_, model_type.objects.all())

    def assertStatusOfMethods(
        self,
        methods_urls: tuple[tuple[str, str], ...],
        expected_status: int
    ) -> None:
        for method_name, url in methods_urls:
            with self.subTest(method_name):
                response = getattr(self.client, method_name)(url)
                self.assertEqual(response.status_code, expected_status)

    def assertStatusAndResponseResult(
        self,
        methods: tuple[str, ...],
        urls: tuple[str, ...],
        data: tuple[dict, ...],
        expected_statuses: tuple[int, ...],
        model_type: type[Model],
        serializer_class: type[ModelSerializer]
    ) -> None:
        for index in range(len(methods)):
            response = getattr(
                self.client, methods[index]
            )(urls[index], data=data[index])

            object_ = model_type.objects.get(pk=response.data["id"])
            serializer = serializer_class(object_)

            object_.refresh_from_db()

            self.assertEqual(response.status_code, expected_statuses[index])
            self.assertEqual(serializer.data, response.data)
