from drf_spectacular.openapi import OpenApiResponse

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
