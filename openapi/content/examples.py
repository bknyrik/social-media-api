from drf_spectacular.openapi import OpenApiExample


CONTENT_IS_BLANK_EXAMPLE = OpenApiExample(
    name="Content is blank",
    value={"content": ["This field may not be blank."]}
)

POST_INVALID_PK_EXAMPLE = OpenApiExample(
    name="Post invalid pk",
    value={"post": ["Invalid pk \"0\" - object does not exist."]}
)

USER_DOESNT_HAVE_PROFILE = OpenApiExample(
    name="User doesn't have profile",
    value={"detail": "You do not have permission to perform this action."}
)

DOESNT_BELONG_TO_CURRENT_PROFILE_EXAMPLE = OpenApiExample(
    name="Doesn't belong to current user profile",
    value={"detail": "You do not have permission to perform this action."}
)
