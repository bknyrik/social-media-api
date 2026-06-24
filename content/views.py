import json
import base64

from django.db.models import QuerySet
from rest_framework import (
    generics,
    viewsets,
    mixins,
    permissions as drf_permissions,
    status
)
from rest_framework.request import Request
from rest_framework.response import Response

from user import (
    permissions
)
from content import models, serializers, pagination, filters


class HashtagViewSet(viewsets.ModelViewSet):
    queryset = models.Hashtag.objects.all()
    serializer_class = serializers.HashtagSerializer
    pagination_class = pagination.HashtagPaginationSet
    permission_classes = (drf_permissions.IsAdminUser,)


class ManageUserProfileAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = models.Profile.objects.all()
    permission_classes = (permissions.HasProfile,)

    def get_serializer_class(self) -> type[serializers.ProfileSerializer]:
        if self.request.method == "GET":
            return serializers.ProfileListRetrieveSerializer

        return serializers.ProfileSerializer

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
    permission_classes = (permissions.DoesntHaveProfileOrReadOnly,)

    def get_serializer_class(self) -> type[serializers.ProfileSerializer]:
        if self.action in ("list", "retrieve"):
            return serializers.ProfileListRetrieveSerializer

        return serializers.ProfileSerializer


class CommentViewSet(viewsets.ModelViewSet):
    queryset = models.Comment.objects.select_related("post")
    filterset_fields = ("post",)
    pagination_class = pagination.CommentPaginationSet
    permission_classes = (
        permissions.OwnToProfileOrHasProfileToCreateOrReadOnly,
    )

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
    permission_classes = (
        permissions.OwnToProfileOrHasProfileToCreateOrReadOnly,
    )

    def get_serializer_class(self) -> type[serializers.PostSerializer]:
        if self.action in ("list", "retrieve"):
            return serializers.PostListRetrieveSerializer

        elif self.action in ("update", "partial_update"):
            return serializers.PostUpdateSerializer

        return serializers.PostSerializer

    def create(self, request: Request, *args, **kwargs) -> Response:
        if request.data["created_at"]:
            serializer = serializers.PostSerializer(
                data=request.data,
                context={"request": request}
            )
            serializer.is_valid(raise_exception=True)

            post_data = serializer.validated_data
            post_data["profile_id"] = post_data.pop("profile").pk
            post_data["hashtags"] = tuple(
                hashtag.pk for hashtag in post_data["hashtags"]
            )
            create_post_at = post_data.pop("created_at")

            models.PostDataCreationAt.objects.create(
                create_post_at=create_post_at,
                post_data=post_data
            )
            return Response(
                data={
                    "accepted": f"Post will be created at {create_post_at}"
                },
                status=status.HTTP_202_ACCEPTED
            )

        return super().create(request, *args, **kwargs)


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

    def get_serializer_class(self) -> type[serializers.LikeSerializer]:
        if self.action == "list":
            return serializers.LikeListSerializer

        return serializers.LikeSerializer
