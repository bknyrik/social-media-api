from django.contrib.auth import get_user_model
from rest_framework import generics
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from drf_spectacular.utils import extend_schema
from rest_framework_simplejwt.views import (
    TokenBlacklistView as JWTTokenBlacklistView,
    TokenVerifyView as JWTTokenVerifyView,
    TokenRefreshView as JWTTokenRefreshView,
    TokenObtainPairView as JWTTokenObtainPairView
)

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

    @extend_schema(
        summary="Completely update current user",
        description=(
            "Takes all user credentials and returns completed "
            "updated information about current user."
        ),
        responses=responses.USER_UPDATE_RESPONSES
    )
    def put(self, request: Request, *args, **kwargs) -> Response:
        return super().put(request, *args, **kwargs)

    @extend_schema(
        summary="Partially update current user",
        description=(
            "Takes user credentials and returns partial updated "
            "information about current user."
        ),
        responses=responses.USER_PARTIAL_UPDATE_RESPONSES
    )
    def patch(self, request: Request, *args, **kwargs) -> Response:
        return super().patch(request, *args, **kwargs)

    def get_object(self) -> User:
        return self.request.user


class TokenBlacklistView(JWTTokenBlacklistView):

    @extend_schema(
        summary="Add refresh token to blacklist",
        responses=responses.TOKEN_BLACKLIST_RESPONSES
    )
    def post(self, request: Request, *args, **kwargs) -> Response:
        return super().post(request, *args, **kwargs)


class TokenVerifyView(JWTTokenVerifyView):

    @extend_schema(
        summary="Verify token if it is valid",
        responses=responses.TOKEN_VERIFY_RESPONSES
    )
    def post(self, request: Request, *args, **kwargs) -> Response:
        return super().post(request, *args, **kwargs)


class TokenRefreshView(JWTTokenRefreshView):

    @extend_schema(
        summary="Refresh access token",
        responses=responses.REFRESH_TOKEN_RESPONSES
    )
    def post(self, request: Request, *args, **kwargs) -> Response:
        return super().post(request, *args, **kwargs)


class TokenObtainPairView(JWTTokenObtainPairView):

    @extend_schema(
        summary="Get access and refresh tokens",
        responses=responses.TOKEN_OBTAIN_RESPONSES,
    )
    def post(self, request: Request, *args, **kwargs) -> Response:
        return super().post(request, *args, **kwargs)
