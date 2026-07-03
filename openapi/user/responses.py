from rest_framework import status
from drf_spectacular.openapi import OpenApiResponse, OpenApiTypes

from user.serializers import UserSerializer
from openapi.user import examples


USER_IS_REGISTERED = OpenApiResponse(
    response=UserSerializer,
    description="User is registered."
)

USER_IS_UPDATED = OpenApiResponse(
    response=UserSerializer,
    description="User is updated."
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
    status.HTTP_201_CREATED: USER_IS_REGISTERED,
    status.HTTP_400_BAD_REQUEST: USER_INVALID_DATA,
    status.HTTP_403_FORBIDDEN: USER_IS_NOT_ADMIN_OR_ANONYMOUS
}

