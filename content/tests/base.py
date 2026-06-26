from rest_framework.test import APITestCase


class BaseAPITestCase(APITestCase):

    def assertStatusOfMethods(
        self,
        methods_urls: tuple[tuple[str, str], ...],
        expected_status: int
    ) -> None:
        for method_name, url in methods_urls:
            with self.subTest(method_name):
                response = getattr(self.client, method_name)(url)
                self.assertEqual(response.status_code, expected_status)
