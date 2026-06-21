from rest_framework import generics, viewsets

from user import serializers, models


class RegisterUserAPIView(generics.CreateAPIView):
    serializer_class = serializers.RegisterUserSerializer


class ProfileViewSet(viewsets.ModelViewSet):
    queryset = models.Profile.objects.all()
    serializer_class = serializers.ProfileSerializer
