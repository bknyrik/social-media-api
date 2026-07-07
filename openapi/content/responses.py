from drf_spectacular.openapi import OpenApiResponse

from content import serializers


GOT_COMMENTS_INFO = OpenApiResponse(
    description="Got information about comments",
    response=serializers.CommentListRetrieveSerializer
)

