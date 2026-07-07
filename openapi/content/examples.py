from drf_spectacular.openapi import OpenApiExample


CONTENT_IS_BLANK_EXAMPLE = OpenApiExample(
    name="Content is blank",
    value={"content": ["This field may not be blank."]}
)

POST_INVALID_PK_EXAMPLE = OpenApiExample(
    name="Post invalid pk",
    value={"post": ["Invalid pk \"0\" - object does not exist."]}
)

NAME_IS_BLANK_EXAMPLE = OpenApiExample(
    name="Name is blank",
    value={"name": ["This field may not be blank."]}
)

HASHTAG_EXISTS_EXAMPLE = OpenApiExample(
    name="Hashtag exists",
    value={"name": ["hashtag with this name already exists."]}
)
