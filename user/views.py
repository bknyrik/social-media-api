from rest_framework import generics, viewsets

from user import serializers, models


class RegisterUserAPIView(generics.CreateAPIView):
    serializer_class = serializers.RegisterUserSerializer


class ProfileViewSet(viewsets.ModelViewSet):
    queryset = models.Profile.objects.all()

    def get_serializer_class(self) -> type[serializers.ProfileSerializer]:
        if self.action in ("list", "retrieve"):
            return serializers.ProfileListRetrieveSerializer

        return serializers.ProfileSerializer
