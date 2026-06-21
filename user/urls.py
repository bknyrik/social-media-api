from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from user.views import (
    RegisterUserAPIView,
)


urlpatterns = [
    path("register/", RegisterUserAPIView.as_view(), name="user-register"),
    path("token/obtain/", TokenObtainPairView.as_view(), name="token-obtain"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token-refresh")
]

app_name = "user"
