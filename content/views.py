from django.db.models import QuerySet
from rest_framework import (
    generics,
    viewsets,
    mixins,
    permissions as drf_permissions
)

from user import (
    models,
    serializers as user_serializers,
    pagination,
    filters,
    permissions
)
from content import serializers


class HashtagViewSet(viewsets.ModelViewSet):
    queryset = models.Hashtag.objects.all()
    serializer_class = serializers.HashtagSerializer
    pagination_class = pagination.HashtagPaginationSet
    permission_classes = (drf_permissions.IsAdminUser,)


class ManageUserProfileAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = models.Profile.objects.all()
    permission_classes = (permissions.UserHasProfile,)

    def get_serializer_class(self) -> type[user_serializers.ProfileSerializer]:
        if self.request.method == "GET":
            return user_serializers.ProfileListRetrieveSerializer

        return user_serializers.ProfileSerializer

    def get_object(self) -> models.Profile:
        return self.request.user.profile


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
    permission_classes = (permissions.UserDoesntHaveProfileOrReadOnly,)

    def get_serializer_class(self) -> type[user_serializers.ProfileSerializer]:
        if self.action in ("list", "retrieve"):
            return user_serializers.ProfileListRetrieveSerializer

        return user_serializers.ProfileSerializer


class CommentViewSet(viewsets.ModelViewSet):
    queryset = models.Comment.objects.select_related("post")
    filterset_fields = ("post",)
    pagination_class = pagination.CommentPaginationSet

    def get_queryset(self) -> QuerySet[models.Comment]:
        queryset = self.queryset

        if self.action == "list":
            queryset = queryset.select_related("profile")

        return queryset

    def get_serializer_class(self) -> type[user_serializers.CommentSerializer]:
        if self.action in ("list", "retrieve"):
            return user_serializers.CommentListRetrieveSerializer

        return user_serializers.CommentSerializer


class PostViewSet(viewsets.ModelViewSet):
    queryset = models.Post.objects.prefetch_related(
        "hashtags",
        "likes",
        "comments"
    )
    filterset_class = filters.PostFilterSet
    pagination_class = pagination.PostPaginationSet

    def get_serializer_class(self) -> type[user_serializers.PostSerializer]:
        if self.action in ("list", "retrieve"):
            return user_serializers.PostListRetrieveSerializer

        return user_serializers.PostSerializer


class LikeViewSet(
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    mixins.DestroyModelMixin,
    viewsets.GenericViewSet
):
    queryset = models.Like.objects.select_related("post")
    pagination_class = pagination.LikePaginationSet
    permission_classes = (drf_permissions.IsAuthenticated,)

    def get_queryset(self) -> QuerySet[models.Like]:
        return self.queryset.filter(profile_id=self.request.user.profile.id)

    def get_serializer_class(self) -> type[user_serializers.LikeSerializer]:
        if self.action == "list":
            return user_serializers.LikeListSerializer

        return user_serializers.LikeSerializer
