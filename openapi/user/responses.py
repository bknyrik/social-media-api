from drf_spectacular.openapi import OpenApiResponse

from user.serializers import UserSerializer


USER_IS_REGISTERED = OpenApiResponse(
    response=UserSerializer,
    description="User is registered."
)
