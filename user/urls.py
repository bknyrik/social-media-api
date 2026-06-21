from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
)

from user.views import (
    RegisterUserAPIView,
)


urlpatterns = [
    path("register/", RegisterUserAPIView.as_view(), name="user-register"),
    path("token/obtain/", TokenObtainPairView.as_view(), name="token-obtain"),
]

app_name = "user"
