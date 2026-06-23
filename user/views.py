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


class HashtagViewSet(viewsets.ModelViewSet):
    queryset = models.Hashtag.objects.all()
    serializer_class = serializers.HashtagSerializer
    pagination_class = pagination.HashtagPaginationSet
    permission_classes = (IsAdminUser,)


class ProfileViewSet(
    mixins.CreateModelMixin,
    mixins.RetrieveModelMixin,
    mixins.ListModelMixin,
    viewsets.GenericViewSet
):
    queryset = models.Profile.objects.prefetch_related(
        "followings",
        "followers"
    )
    filterset_class = filters.ProfileFilterSet
    pagination_class = pagination.ProfilePaginationSet
    permission_classes = (UserDoesntHaveProfileOrReadOnly,)

    def get_serializer_class(self) -> type[serializers.ProfileSerializer]:
        if self.action in ("list", "retrieve"):
            return serializers.ProfileListRetrieveSerializer

        return serializers.ProfileSerializer


class ManageUserProfileAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = models.Profile.objects.all()
    permission_classes = (UserHasProfile,)

    def get_serializer_class(self) -> type[serializers.ProfileSerializer]:
        if self.request.method == "GET":
            return serializers.ProfileListRetrieveSerializer

        return serializers.ProfileSerializer

    def get_object(self) -> models.Profile:
        return self.request.user.profile


class CommentViewSet(viewsets.ModelViewSet):
    queryset = models.Comment.objects.select_related("post")
    filterset_fields = ("post",)
    pagination_class = pagination.CommentPaginationSet

    def get_queryset(self) -> QuerySet[models.Comment]:
        queryset = self.queryset

        if self.action == "list":
            queryset = queryset.select_related("profile")

        return queryset

    def get_serializer_class(self) -> type[serializers.CommentSerializer]:
        if self.action in ("list", "retrieve"):
            return serializers.CommentListRetrieveSerializer

        return serializers.CommentSerializer


class PostViewSet(viewsets.ModelViewSet):
    queryset = models.Post.objects.prefetch_related(
        "hashtags",
        "likes",
        "comments"
    )
    filterset_class = filters.PostFilterSet
    pagination_class = pagination.PostPaginationSet

    def get_serializer_class(self) -> type[serializers.PostSerializer]:
        if self.action in ("list", "retrieve"):
            return serializers.PostListRetrieveSerializer

        return serializers.PostSerializer


class LikeViewSet(
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    mixins.DestroyModelMixin,
    viewsets.GenericViewSet
):
    queryset = models.Like.objects.select_related("post")
    pagination_class = pagination.LikePaginationSet
    permission_classes = (IsAuthenticated,)

    def get_queryset(self) -> QuerySet[models.Like]:
        return self.queryset.filter(profile_id=self.request.user.profile.id)

    def get_serializer_class(self) -> type[serializers.LikeSerializer]:
        if self.action == "list":
            return serializers.LikeListSerializer

        return serializers.LikeSerializer
