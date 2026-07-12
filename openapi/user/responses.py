from rest_framework import status
from rest_framework_simplejwt.serializers import TokenRefreshSerializer, TokenObtainPairSerializer
from drf_spectacular.openapi import OpenApiResponse, OpenApiTypes

from user.serializers import UserSerializer
from openapi.user import examples


GOT_USER_INFORMATION = OpenApiResponse(
    response=UserSerializer,
    description="Got information about user."
)

USER_IS_NOT_AUTHORIZED = OpenApiResponse(
    response={
        "example": {"detail": "Authentication credentials were not provided."}
    },
    description="User is not authorized."
)

USER_IS_NOT_ADMIN_OR_ANONYMOUS = OpenApiResponse(
    response=examples.HTTP_403_FORBIDDEN_EXAMPLE,
    description="User is not an admin/anonymous to perform this action."
)

USER_INVALID_DATA = OpenApiResponse(
    description="Got invalid user data.",
    response=OpenApiTypes.OBJECT,
    examples=[
        examples.EMAIL_IS_BLANK,
        examples.EMAIL_IS_INVALID,
        examples.PASSWORD_IS_BLANK,
        examples.PASSWORD_HAS_INVALID_LENGTH,
    ]
)

USER_REGISTER_RESPONSES = {
    status.HTTP_201_CREATED: GOT_USER_INFORMATION,
    status.HTTP_400_BAD_REQUEST: USER_INVALID_DATA,
    status.HTTP_403_FORBIDDEN: USER_IS_NOT_ADMIN_OR_ANONYMOUS
}

USER_RETRIEVE_RESPONSES = {
    status.HTTP_200_OK: GOT_USER_INFORMATION,
    status.HTTP_401_UNAUTHORIZED: USER_IS_NOT_AUTHORIZED,
}

USER_UPDATE_RESPONSES = {
    status.HTTP_200_OK: GOT_USER_INFORMATION,
    status.HTTP_400_BAD_REQUEST: USER_INVALID_DATA,
    status.HTTP_401_UNAUTHORIZED: USER_IS_NOT_AUTHORIZED,
}

USER_PARTIAL_UPDATE_RESPONSES = USER_UPDATE_RESPONSES

REFRESH_TOKEN_IS_ADDED_TO_BLACKLIST = OpenApiResponse(
    response={"example": {}},
    description="Token is added to blacklist."
)

REFRESH_TOKEN_INVALID_DATA = OpenApiResponse(
    response=OpenApiTypes.OBJECT,
    description="Got invalid input data.",
    examples=[
        examples.REFRESH_TOKEN_IS_BLANK,
        examples.TOKEN_IS_INVALID
    ]
)

TOKEN_IS_EXPIRED = OpenApiResponse(
    description="Token is expired.",
    response={
        "example": {"detail": "Token is expired", "code": "token_not_valid"}
    }
)

TOKEN_IS_INVALID = OpenApiResponse(
    response=OpenApiTypes.OBJECT,
    description="Token is invalid",
    examples=[
        examples.TOKEN_IS_EXPIRED_EXAMPLE,
        examples.TOKEN_HAS_WRONG_TYPE_EXAMPLE
    ]
)

TOKEN_BLACKLIST_RESPONSES = {
    status.HTTP_200_OK: REFRESH_TOKEN_IS_ADDED_TO_BLACKLIST,
    status.HTTP_400_BAD_REQUEST: REFRESH_TOKEN_INVALID_DATA,
    status.HTTP_401_UNAUTHORIZED: TOKEN_IS_INVALID
}

TOKEN_IS_VALID = OpenApiResponse(
    description="Token is valid",
    response={"example": {}},
)

TOKEN_IS_BLANK = OpenApiResponse(
    description="Token is blank",
    response={"example": {"token": ["This field may not be blank."]}}
)

TOKEN_VERIFY_RESPONSES = {
    status.HTTP_200_OK: TOKEN_IS_VALID,
    status.HTTP_400_BAD_REQUEST: TOKEN_IS_BLANK,
    status.HTTP_401_UNAUTHORIZED: TOKEN_IS_INVALID
}

GOT_ACCESS_TOKEN = OpenApiResponse(
    description="Got a new access token",
    response=TokenRefreshSerializer
)

REFRESH_TOKEN_IS_BLANK = OpenApiResponse(
    description="Refresh token is blank",
    response={"example": {"refresh": ["This field may not be blank."]}}
)

REFRESH_TOKEN_RESPONSES = {
    status.HTTP_200_OK: GOT_ACCESS_TOKEN,
    status.HTTP_400_BAD_REQUEST: REFRESH_TOKEN_IS_BLANK,
    status.HTTP_401_UNAUTHORIZED: TOKEN_IS_INVALID,
}

GOT_ACCESS_AND_REFRESH_TOKENS = OpenApiResponse(
    response=TokenObtainPairSerializer,
    description="Got access and refresh tokens"
)

TOKEN_OBTAIN_INVALID_INPUT_DATA = OpenApiResponse(
    description="Got invalid input data.",
    response=OpenApiTypes.OBJECT,
    examples=[
        examples.EMAIL_IS_BLANK,
        examples.PASSWORD_IS_BLANK
    ]
)

ACCOUNT_NOT_FOUND = OpenApiResponse(
    description="Account not found.",
    response={
        "example": {
            "detail": "No active account found with the given credentials"
        }
    }
)

TOKEN_OBTAIN_RESPONSES = {
    status.HTTP_200_OK: GOT_ACCESS_AND_REFRESH_TOKENS,
    status.HTTP_400_BAD_REQUEST: TOKEN_OBTAIN_INVALID_INPUT_DATA,
    status.HTTP_401_UNAUTHORIZED: ACCOUNT_NOT_FOUND,
}
