from rest_framework import generics, viewsets, status
from rest_framework.decorators import action
from rest_framework.request import Request
from rest_framework.response import Response

from user import serializers, models


class RegisterUserAPIView(generics.CreateAPIView):
    serializer_class = serializers.RegisterUserSerializer


class ProfileViewSet(viewsets.ModelViewSet):
    queryset = models.Profile.objects.all()

    def get_serializer_class(self) -> type[serializers.ProfileSerializer]:
        action_is_current_profile = (
            (self.action, self.request.method) == ("current_profile", "GET")
        )

        if self.action in ("list", "retrieve") or action_is_current_profile:
            return serializers.ProfileListRetrieveSerializer

        return serializers.ProfileSerializer

    @action(
        methods=("GET", "PUT", "PATCH", "DELETE"),
        detail=False,
        url_path="my-profile"
    )
    def current_profile(self, request: Request, pk: int | None = None) -> Response:
        profile = self.queryset.filter(user_id=self.request.user.id).first()

        if request.method == "GET":
            if not profile:
                return Response(
                    {"detail": "Profile not found."},
                    status=status.HTTP_404_NOT_FOUND
                )

            serializer = self.get_serializer(profile)
            return Response(serializer.data, status=status.HTTP_200_OK)

        if request.method == "DELETE":
            profile.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)

        serializer_data = {
            "instance": profile,
            "data": request.data,
            "partial": request.method == "PATCH"
        }
        serializer = self.get_serializer(**serializer_data)

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data, status=status.HTTP_200_OK)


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
