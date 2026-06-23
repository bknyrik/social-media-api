from rest_framework.pagination import PageNumberPagination


class BasePaginationSet(PageNumberPagination):
    page_size_query_param = "page_size"


class ProfilePaginationSet(BasePaginationSet):
    page_size = 10
    max_page_size = 20
