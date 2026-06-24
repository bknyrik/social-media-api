from django.db.models import QuerySet
from django.contrib.auth import get_user_model
from rest_framework import generics, viewsets, mixins
from rest_framework.permissions import (
    IsAuthenticated,
    IsAdminUser
)

from user import serializers, models, filters, pagination
from user.permissions import (
    IsAdminOrAnonymous,
    UserHasProfile,
    UserDoesntHaveProfileOrReadOnly
)


User = get_user_model()


class RegisterUserAPIView(generics.CreateAPIView):
    serializer_class = serializers.UserSerializer
    permission_classes = (IsAdminOrAnonymous,)


class ManageUserAPIView(generics.RetrieveUpdateAPIView):
    serializer_class = serializers.UserSerializer
    permission_classes = (IsAuthenticated,)

    def get_object(self) -> User:
        return self.request.user


class ManageUserProfileAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = models.Profile.objects.all()
    permission_classes = (UserHasProfile,)

    def get_serializer_class(self) -> type[serializers.ProfileSerializer]:
        if self.request.method == "GET":
            return serializers.ProfileListRetrieveSerializer

        return serializers.ProfileSerializer

    def get_object(self) -> models.Profile:
        return self.request.user.profile
