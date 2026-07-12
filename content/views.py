import os
import uuid
import json

from django.conf import settings
from django.utils.text import slugify
from django.db.models import QuerySet
from rest_framework import (
    generics,
    viewsets,
    mixins,
    status
)
from rest_framework.request import Request
from rest_framework.response import Response
from django_celery_beat.models import PeriodicTask, ClockedSchedule
from drf_spectacular.utils import extend_schema

from content import models, serializers, pagination, filters
from user.permissions import (
    IsAdminOrReadOnly,
    HasProfile,
    DoesntHaveProfileOrReadOnly,
    HasProfileToPerformActionsOrReadOnly
)
from openapi.content import responses, parameters


class HashtagViewSet(viewsets.ModelViewSet):
    queryset = models.Hashtag.objects.all()
    serializer_class = serializers.HashtagSerializer
    pagination_class = pagination.HashtagPaginationSet
    permission_classes = (IsAdminOrReadOnly,)

    @extend_schema(
        description=(
            "Returns list with information about hashtags. "
            "This list can be paginated."
        ),
        summary="Get all hashtags",
        responses=responses.HASHTAG_LIST_RESPONSES
    )
    def list(self, request: Request, *args, **kwargs) -> Response:
        return super().list(request, *args, **kwargs)

    @extend_schema(
        summary="Create hashtag",
        description="Takes name and returns information about created hashtag.",
        responses=responses.HASHTAG_CREATE_RESPONSES
    )
    def create(self, request: Request, *args, **kwargs) -> Response:
        return super().create(request, *args, **kwargs)

    @extend_schema(
        summary="Get hashtag by id",
        description="Returns information about hashtag by its identifier",
        responses=responses.HASHTAG_RETRIEVE_RESPONSES
    )
    def retrieve(self, request: Request, *args, **kwargs) -> Response:
        return super().retrieve(request, *args, **kwargs)

    @extend_schema(
        summary="Completely update hashtag by id",
        description=(
            "Takes name and returns information about "
            "updated hashtag by its identifier"
        ),
        responses=responses.HASHTAG_UPDATE_RESPONSES
    )
    def update(self, request: Request, *args, **kwargs) -> Response:
        return super().update(request, *args, **kwargs)

    @extend_schema(
        summary="Partially update hashtag by id",
        description=(
            "Takes name and returns information about "
            "partially updated hashtag by its identifier"
        ),
        responses=responses.HASHTAG_PARTIAL_UPDATE_RESPONSES
    )
    def partial_update(self, request: Request, *args, **kwargs) -> Response:
        return super().partial_update(request, *args, **kwargs)

    @extend_schema(
        summary="Delete hashtag by id",
        description="Deletes hashtag by its identifier and returns nothing.",
        responses=responses.HASHTAG_DESTROY_RESPONSES
    )
    def destroy(self, request: Request, *args, **kwargs) -> Response:
        return super().destroy(request, *args, **kwargs)


class ManageUserProfileAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = models.Profile.objects.all()
    permission_classes = (HasProfile,)

    def get_serializer_class(self) -> type[serializers.ProfileSerializer]:
        if self.request.method == "GET":
            return serializers.ProfileListRetrieveSerializer

        return serializers.ProfileSerializer

    def get_object(self) -> models.Profile:
        return self.request.user.profile

    @extend_schema(
        description="Returns information about profile of current user.",
        summary="Get profile by current user",
        responses=responses.PROFILE_MANAGE_RETRIEVE_RESPONSES
    )
    def get(self, request: Request, *args, **kwargs) -> Response:
        return super().get(request, *args, **kwargs)

    @extend_schema(
        description=(
            "Takes data and returns information "
            "about updated current user profile."
        ),
        summary="Completely update current user profile",
        responses=responses.PROFILE_UPDATE_RESPONSES
    )
    def put(self, request: Request, *args, **kwargs) -> Response:
        return super().put(request, *args, **kwargs)

    @extend_schema(
        description=(
            "Takes data and returns information "
            "about partially updated current user profile."
        ),
        summary="Partially update current user profile",
        responses=responses.PROFILE_PARTIAL_UPDATE_RESPONSES
    )
    def patch(self, request: Request, *args, **kwargs) -> Response:
        return super().patch(request, *args, **kwargs)

    @extend_schema(
        description="Deletes current user profile and returns nothing.",
        summary="Delete current user profile",
        responses=responses.PROFILE_DESTROY_RESPONSES
    )
    def delete(self, request: Request, *args, **kwargs) -> Response:
        return super().delete(request, *args, **kwargs)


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
    permission_classes = (DoesntHaveProfileOrReadOnly,)

    def get_serializer_class(self) -> type[serializers.ProfileSerializer]:
        if self.action in ("list", "retrieve"):
            return serializers.ProfileListRetrieveSerializer

        return serializers.ProfileSerializer

    @extend_schema(
        description=(
            "Returns list with information about profiles. "
            "This list can be filtered by gender, marital status, "
            "username, birth date, followings and paginated."
        ),
        summary="Get all profiles",
        responses=responses.PROFILE_LIST_RESPONSES
    )
    def list(self, request: Request, *args, **kwargs) -> Response:
        return super().list(request, *args, **kwargs)

    @extend_schema(
        description=(
            "Takes data and returns information about created profile. "
            "Profile can be created only if current user doesn't have it own."
        ),
        summary="Create profile",
        responses=responses.PROFILE_CREATE_RESPONSES
    )
    def create(self, request: Request, *args, **kwargs) -> Response:
        return super().create(request, *args, **kwargs)

    @extend_schema(
        description="Returns information about profile by its identifier.",
        summary="Get profile by id",
        responses=responses.PROFILE_RETRIEVE_RESPONSES
    )
    def retrieve(self, request: Request, *args, **kwargs) -> Response:
        return super().retrieve(request, *args, **kwargs)


class CommentViewSet(viewsets.ModelViewSet):
    queryset = models.Comment.objects.select_related("post")
    filterset_fields = ("post",)
    pagination_class = pagination.CommentPaginationSet
    permission_classes = (HasProfileToPerformActionsOrReadOnly,)

    def get_queryset(self) -> QuerySet[models.Comment]:
        queryset = self.queryset

        if self.action == "list":
            queryset = queryset.select_related("profile")

        return queryset

    def get_serializer_class(self) -> type[serializers.CommentSerializer]:
        if self.action in ("list", "retrieve"):
            return serializers.CommentListRetrieveSerializer

        return serializers.CommentSerializer

    @extend_schema(
        summary="Get all comments",
        description=(
            "Returns list with all comments. "
            "This list can be filtered by post and paginated."
        ),
        responses=responses.COMMENT_LIST_RESPONSES,
        parameters=[parameters.POST_PARAMETER]
    )
    def list(self, request: Request, *args, **kwargs) -> Response:
        return super().list(request, *args, **kwargs)

    @extend_schema(
        summary="Create comment",
        description=(
            "Takes user credentials about post id and content"
            " and returns information about created comment. "
            "Comment can be updated if current user has profile."
        ),
        responses=responses.COMMENT_CREATE_RESPONSES
    )
    def create(self, request: Request, *args, **kwargs) -> Response:
        return super().create(request, *args, **kwargs)

    @extend_schema(
        summary="Get comment by id",
        description="Returns information about comment by its identifier.",
        responses=responses.COMMENT_RETRIEVE_RESPONSES
    )
    def retrieve(self, request: Request, *args, **kwargs) -> Response:
        return super().retrieve(request, *args, **kwargs)

    @extend_schema(
        summary="Completely update comment by id",
        description=(
            "Takes user credentials about post and content and returns"
            " information about updated comment by its identifier "
            "Comment can be updated if it belongs"
            " to the current user profile."
        ),
        responses=responses.COMMENT_UPDATE_RESPONSES
    )
    def update(self, request: Request, *args, **kwargs) -> Response:
        return super().update(request, *args, **kwargs)

    @extend_schema(
        summary="Partially update comment by id",
        description=(
            "Takes user credentials about post and content and returns"
            " information about partially updated comment by its identifier "
            "Comment can be updated if it belongs"
            " to the current user profile."
        ),
        responses=responses.COMMENT_UPDATE_RESPONSES
    )
    def partial_update(self, request: Request, *args, **kwargs) -> Response:
        return super().partial_update(request, *args, **kwargs)

    @extend_schema(
        summary="Delete comment by id",
        description="Deletes comment by its identifier and returns nothing.",
        responses=responses.COMMENT_DESTROY_RESPONSES
    )
    def destroy(self, request: Request, *args, **kwargs) -> Response:
        return super().destroy(request, *args, **kwargs)


class PostViewSet(viewsets.ModelViewSet):
    queryset = models.Post.objects.prefetch_related(
        "hashtags",
        "likes",
        "comments"
    )
    filterset_class = filters.PostFilterSet
    pagination_class = pagination.PostPaginationSet
    permission_classes = (HasProfileToPerformActionsOrReadOnly,)

    def get_serializer_class(self) -> type[serializers.PostSerializer]:
        if self.action in ("list", "retrieve"):
            return serializers.PostListRetrieveSerializer

        elif self.action in ("update", "partial_update"):
            return serializers.PostUpdateSerializer

        return serializers.PostSerializer

    @extend_schema(
        description=(
            "Returns list with information about posts. "
            "This list can be filtered by current user, creation date,"
            "followings, hashtags, liked by current user, title and paginated."
        ),
        summary="Get all posts",
        responses=responses.POST_LIST_RESPONSES
    )
    def list(self, request: Request, *args, **kwargs) -> Response:
        return super().list(request, *args, **kwargs)

    @extend_schema(
        description=(
            "Takes data and returns information about created post. "
            "If creation_date was specified, the post will be created "
            "at chosen date and time."
        ),
        summary="Create post",
        responses=responses.POST_CREATE_RESPONSES
    )
    def create(self, request: Request, *args, **kwargs) -> Response:
        if request.data.get("creation_date"):
            serializer = self.get_serializer(
                data=request.data,
                context={"request": request}
            )
            serializer.is_valid(raise_exception=True)

            post_data = serializer.validated_data

            title = post_data["title"]
            creation_date = post_data.pop("creation_date")
            post_data["profile_id"] = post_data.pop("profile").pk
            post_data["hashtags"] = tuple(
                ht.pk for ht in post_data["hashtags"]
            )
            image_file = post_data.pop("image", None)

            if image_file:
                _, ext = os.path.splitext(image_file.name)
                relative_image_path = os.path.join(
                    "upload/images/posts/",
                    f"{slugify(title)}-{uuid.uuid4()}{ext}"
                )
                absolute_image_path = os.path.join(
                    settings.MEDIA_ROOT,
                    relative_image_path
                )
                post_data["image"] = relative_image_path

                with open(absolute_image_path, "wb") as file:
                    file.write(image_file.read())

            schedule = ClockedSchedule.objects.create(
                clocked_time=creation_date,
            )

            post_data["schedule_id"] = schedule.pk

            PeriodicTask.objects.create(
                name=f"Create post {title} at {creation_date}",
                task="content.tasks.create_post",
                clocked=schedule,
                args=json.dumps([post_data]),
                one_off=True,
            )

            response_data = {
                "accepted": f"Post {title} will be created at {creation_date}"
            }

            return Response(
                data=response_data,
                status=status.HTTP_202_ACCEPTED
            )

        return super().create(request, *args, **kwargs)

    @extend_schema(
        description="Returns information about post by its identifier.",
        summary="Get post by id",
        responses=responses.POST_RETRIEVE_RESPONSES
    )
    def retrieve(self, request: Request, *args, **kwargs) -> Response:
        return super().retrieve(request, *args, **kwargs)

    @extend_schema(
        description=(
            "Takes data and returns information about "
            "updated post by its identifier."
            "Post can be updated if it belongs to current user profile."
        ),
        summary="Completely update the post by id",
        responses=responses.POST_UPDATE_RESPONSES
    )
    def update(self, request: Request, *args, **kwargs) -> Response:
        return super().update(request, *args, **kwargs)

    @extend_schema(
        description=(
            "Takes data and returns information about "
            "partially updated post by its identifier."
            "Post can be updated if it belongs to current user profile."
        ),
        summary="Partially update the post by id",
        responses=responses.POST_PARTIAL_UPDATE_RESPONSES
    )
    def partial_update(self, request: Request, *args, **kwargs) -> Response:
        return super().partial_update(request, *args, **kwargs)

    @extend_schema(
        description=(
            "Deletes post by its identifier and returns nothing. "
            "Post can be deleted if it belongs to current user profile."
        ),
        summary="Delete post by id",
        responses=responses.POST_DESTROY_RESPONSES
    )
    def destroy(self, request: Request, *args, **kwargs) -> Response:
        return super().destroy(request, *args, **kwargs)


class LikeViewSet(
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    mixins.DestroyModelMixin,
    viewsets.GenericViewSet
):
    queryset = models.Like.objects.select_related("post")
    pagination_class = pagination.LikePaginationSet
    permission_classes = (HasProfile,)

    def get_queryset(self) -> QuerySet[models.Like]:
        return self.queryset.filter(profile_id=self.request.user.profile.id)

    def get_serializer_class(self) -> type[serializers.LikeSerializer]:
        if self.action == "list":
            return serializers.LikeListSerializer

        return serializers.LikeSerializer

    @extend_schema(
        description=(
            "Returns list with information about likes "
            "by current user profile. This list can be paginated."
        ),
        summary="Get all likes",
        responses=responses.LIKE_LIST_RESPONSES
    )
    def list(self, request: Request, *args, **kwargs) -> Response:
        return super().list(request, *args, **kwargs)

    @extend_schema(
        description=(
            "Takes post id and returns information about created like "
            "by current user profile. Like can be created if user has profile."
        ),
        summary="Create like",
        responses=responses.LIKE_LIST_RESPONSES
    )
    def create(self, request: Request, *args, **kwargs) -> Response:
        return super().create(request, *args, **kwargs)

    @extend_schema(
        description="Deletes like by its identifier and returns nothing",
        summary="Delete like by id",
        responses=responses.LIKE_DESTROY_RESPONSES
    )
    def destroy(self, request: Request, *args, **kwargs) -> Response:
        return super().destroy(request, *args, **kwargs)
