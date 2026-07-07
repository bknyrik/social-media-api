from rest_framework import status
from drf_spectacular.openapi import OpenApiResponse, OpenApiTypes

from openapi.content import examples
from content import serializers


GOT_COMMENTS_INFO = OpenApiResponse(
    description="Got information about comments",
    response=serializers.CommentListRetrieveSerializer
)

POST_INVALID_CHOICE = OpenApiResponse(
    description="Invalid post choice.",
    response={
        "example": {
            "post": [
                "Select a valid choice. "
                "That choice is not one of the available choices."
            ]
        }
    }
)

PAGE_NOT_FOUND = OpenApiResponse(
    description="Page not found.",
    response={"example": {"detail": "Invalid page."}}
)


COMMENT_LIST_RESPONSES = {
    status.HTTP_200_OK: GOT_COMMENTS_INFO,
    status.HTTP_400_BAD_REQUEST: POST_INVALID_CHOICE,
    status.HTTP_404_NOT_FOUND: PAGE_NOT_FOUND
}

COMMENT_IS_CREATED = OpenApiResponse(
    description="Got information about created comment.",
    response=serializers.CommentSerializer
)

COMMENT_INVALID_DATA = OpenApiResponse(
    description="Got invalid comment input data.",
    response=OpenApiTypes.OBJECT,
    examples=[
        examples.CONTENT_IS_BLANK_EXAMPLE,
        examples.POST_INVALID_PK_EXAMPLE
    ]
)
