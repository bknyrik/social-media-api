from django.contrib.auth import get_user_model
from rest_framework import generics, viewsets

from user import serializers, models


User = get_user_model()


class RegisterUserAPIView(generics.CreateAPIView):
    serializer_class = serializers.RegisterUserSerializer


class ManageUserAPIView(generics.RetrieveUpdateAPIView):
    serializer_class = serializers.UserSerializer

    def get_object(self) -> User:
        return self.request.user


class HashtagViewSet(viewsets.ModelViewSet):
    queryset = models.Hashtag.objects.all()
    serializer_class = serializers.HashtagSerializer


class ProfileViewSet(viewsets.ModelViewSet):
    queryset = models.Profile.objects.all()

    def get_serializer_class(self) -> type[serializers.ProfileSerializer]:
        action_is_current_profile = (
            (self.action, self.request.method) == ("current_profile", "GET")
        )

        if self.action in ("list", "retrieve") or action_is_current_profile:
            return serializers.ProfileListRetrieveSerializer

        return serializers.ProfileSerializer


class ManageUserProfileAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = models.Profile.objects.all()
    serializer_class = serializers.ProfileSerializer

    def get_object(self) -> models.Profile:
        return self.request.user.profile


class PostViewSet(viewsets.ModelViewSet):
    queryset = models.Post.objects.all()

    def get_serializer_class(self) -> type[serializers.PostSerializer]:
        if self.action in ("list", "retrieve"):
            return serializers.PostListRetrieveSerializer

        return serializers.PostSerializer


class LikePostAPIView(generics.CreateAPIView):
    serializer_class = serializers.LikeSerializer


class UnlikePostAPIView(generics.DestroyAPIView):
    queryset = models.Like.objects.all()
