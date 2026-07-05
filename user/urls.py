from django.urls import path

from user.views import (
    RegisterUserAPIView,
    ManageUserAPIView,
    TokenBlacklistView,
    TokenVerifyView,
    TokenRefreshView,
    TokenObtainPairView
)


urlpatterns = [
    path("register/", RegisterUserAPIView.as_view(), name="user-register"),
    path("me/", ManageUserAPIView.as_view(), name="user-manage"),
    path("token/obtain/", TokenObtainPairView.as_view(), name="token-obtain"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token-refresh"),
    path("token/verify/", TokenVerifyView.as_view(), name="token-verify"),
    path("token/blacklist/", TokenBlacklistView.as_view(), name="token-blacklist"),
]

app_name = "user"
