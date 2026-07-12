from drf_spectacular.openapi import OpenApiParameter, OpenApiTypes


POST_PARAMETER = OpenApiParameter(
    name="post",
    description="Filter by post",
    type=OpenApiTypes.NUMBER,
)
