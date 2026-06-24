from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView,
    TokenBlacklistView
)

from user.views import (
    RegisterUserAPIView,
    ManageUserAPIView,
    ManageUserProfileAPIView,
)


urlpatterns = [
    path("register/", RegisterUserAPIView.as_view(), name="user-register"),
    path("me/", ManageUserAPIView.as_view(), name="user-manage"),
    path(
        "me-profile/",
        ManageUserProfileAPIView.as_view(),
        name="user-manage-profile"
    ),
    path("auth/token/obtain/", TokenObtainPairView.as_view(), name="token-obtain"),
    path("auth/token/refresh/", TokenRefreshView.as_view(), name="token-refresh"),
    path("auth/token/verify/", TokenVerifyView.as_view(), name="token-verify"),
    path("auth/token/blacklist/", TokenBlacklistView.as_view(), name="token-blacklist"),
]

app_name = "user"
