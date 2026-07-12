from rest_framework.pagination import PageNumberPagination


class BasePaginationSet(PageNumberPagination):
    page_size_query_param = "page_size"


class ProfilePaginationSet(BasePaginationSet):
    page_size = 10
    max_page_size = 20


class PostPaginationSet(BasePaginationSet):
    page_size = 15
    max_page_size = 30


class CommentPaginationSet(BasePaginationSet):
    page_size = 20
    max_page_size = 30


class HashtagPaginationSet(BasePaginationSet):
    page_size = 20
    max_page_size = 30


class LikePaginationSet(BasePaginationSet):
    page_size = 25
    max_page_size = 40
