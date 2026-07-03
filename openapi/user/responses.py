from drf_spectacular.openapi import OpenApiResponse

from user.serializers import UserSerializer
from openapi.user import examples


USER_IS_REGISTERED = OpenApiResponse(
    response=UserSerializer,
    description="User is registered."
)

USER_IS_NOT_ADMIN_OR_ANONYMOUS = OpenApiResponse(
    response=examples.HTTP_403_FORBIDDEN_EXAMPLE,
    description="User is not an admin/anonymous to perform this action."
)
