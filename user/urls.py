from django.urls import path

from user.views import (
    RegisterUserAPIView,
)


urlpatterns = [
    path("register/", RegisterUserAPIView.as_view(), name="user-register"),
]

app_name = "user"
