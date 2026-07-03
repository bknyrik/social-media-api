from django.contrib.auth import get_user_model
from rest_framework import generics
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from drf_spectacular.utils import extend_schema

from user import serializers
from user.permissions import IsAdminOrAnonymous
from openapi.user import responses


User = get_user_model()


class RegisterUserAPIView(generics.CreateAPIView):
    serializer_class = serializers.UserSerializer
    permission_classes = (IsAdminOrAnonymous,)

    @extend_schema(
        summary="Register user",
        description=(
            "Takes user credentials and returns information about "
            "registered user."
        ),
        responses=responses.USER_REGISTER_RESPONSES
    )
    def post(self, request: Request, *args, **kwargs) -> Response:
        return super().post(request, *args, **kwargs)


class ManageUserAPIView(generics.RetrieveUpdateAPIView):
    serializer_class = serializers.UserSerializer
    permission_classes = (IsAuthenticated,)

    @extend_schema(
        summary="Get current user",
        description="Returns information about current user.",
        responses=responses.USER_RETRIEVE_RESPONSES
    )
    def get(self, request: Request, *args, **kwargs) -> Response:
        return super().get(request, *args, **kwargs)

    def get_object(self) -> User:
        return self.request.user
