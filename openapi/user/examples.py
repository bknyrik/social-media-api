from drf_spectacular.openapi import OpenApiExample


HTTP_403_FORBIDDEN_EXAMPLE = {
    "example": {
        "detail": "You do not have permission to perform this action."
    }
}

EMAIL_IS_BLANK = OpenApiExample(
    name="Email is blank",
    value={"email": ["This field may not be blank."]}
)

PASSWORD_IS_BLANK = OpenApiExample(
    name="Password is blank",
    value={"password": ["This field may not be blank."]}
)

EMAIL_IS_INVALID = OpenApiExample(
    name="Email is invalid",
    value={"email": ["Enter a valid email address."]}
)

PASSWORD_HAS_INVALID_LENGTH = OpenApiExample(
    name="Password has invalid length",
    value={"password": ["Ensure this field has at least 8 characters."]}
)

REFRESH_TOKEN_IS_BLANK = OpenApiExample(
    name="Refresh token is blank",
    value={"refresh": ["This field may not be blank."]}
)

TOKEN_IS_INVALID = OpenApiExample(
    name="Token is invalid",
    value={"detail": "Token is invalid", "code": "token_not_valid"}
)

TOKEN_IS_EXPIRED_EXAMPLE = OpenApiExample(
    name="Token is expired",
    value={"detail": "Token is expired", "code": "token_not_valid"}
)

TOKEN_HAS_WRONG_TYPE_EXAMPLE = OpenApiExample(
    name="Token has wrong type.",
    value={"detail": "Token has wrong type", "code": "token_not_valid"}
)
