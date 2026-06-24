from rest_framework import (
    generics,
    viewsets,
    mixins,
    permissions as drf_permissions
)

from user import (
    models,
    serializers,
    pagination,
    filters,
    permissions
)


class HashtagViewSet(viewsets.ModelViewSet):
    queryset = models.Hashtag.objects.all()
    serializer_class = serializers.HashtagSerializer
    pagination_class = pagination.HashtagPaginationSet
    permission_classes = (drf_permissions.IsAdminUser,)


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

    def get_serializer_class(self) -> type[serializers.ProfileSerializer]:
        if self.action in ("list", "retrieve"):
            return serializers.ProfileListRetrieveSerializer

        return serializers.ProfileSerializer
