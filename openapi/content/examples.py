from drf_spectacular.openapi import OpenApiExample


CONTENT_IS_BLANK_EXAMPLE = OpenApiExample(
    name="Content is blank",
    value={"content": ["This field may not be blank."]}
)
