from __future__ import annotations

from django.db.models import QuerySet
from django_filters.rest_framework import FilterSet
from django_filters import filters

from content import models


class FilterByCurrentUserMixin:

    def filter_by_current_user(
        self,
        queryset: QuerySet,
        name: str,
        value: bool
    ) -> QuerySet:
        if value and hasattr(self.request.user, "profile"):
            queryset = queryset.filter(
                **{name: self.request.user.profile.id}
            )

        return queryset


class ProfileFilterSet(FilterByCurrentUserMixin, FilterSet):
    class Meta:
        model = models.Profile
        fields = (
            "username",
            "gender",
            "marital_status",
            "birth_date"
        )

    username = filters.CharFilter(
        field_name="username",
        lookup_expr="icontains",
        label="Filter by characters in username in any case"
    )
    gender = filters.ChoiceFilter(
        field_name="gender",
        label="Filter by gender",
        choices=models.Profile.GenderChoices
    )
    marital_status = filters.ChoiceFilter(
        field_name="marital_status",
        label="Filter by marital_status",
        choices=models.Profile.MaritalStatusChoices
    )
    birth_date = filters.DateFilter(
        field_name="birth_date",
        label="Filter by birth date",
        lookup_expr="date"
    )
    followings = filters.BooleanFilter(
        field_name="followers__id",
        label="Filter by followings of current user",
        method="filter_by_current_user"
    )
    followers = filters.BooleanFilter(
        field_name="followings__id",
        label="Filter by followers of current user",
        method="filter_by_current_user"
    )


class PostFilterSet(FilterByCurrentUserMixin, FilterSet):

    class Meta:
        model = models.Post
        fields = (
            "title",
            "created_at",
            "hashtags",
            "followings",
            "by_current_user",
            "liked_by_current_user"
        )

    title = filters.CharFilter(
        field_name="title",
        lookup_expr="icontains",
        label="Filter by characters in title in any case"
    )
    created_at = filters.DateTimeFilter(
        field_name="created_at",
        label="Filter by date of post creation",
        lookup_expr="date"
    )
    hashtags = filters.ModelMultipleChoiceFilter(
        queryset=models.Hashtag.objects.all(),
        field_name="hashtags",
        label="Filter by hashtags",
    )
    followings = filters.BooleanFilter(
        field_name="profile__followers__id",
        label="Filter by followings",
        method="filter_by_current_user"
    )
    by_current_user = filters.BooleanFilter(
        field_name="profile_id",
        label="Filter by current user",
        method="filter_by_current_user"
    )
    liked_by_current_user = filters.BooleanFilter(
        field_name="likes__profile_id",
        label="Filter by current user that has liked",
        method="filter_by_current_user",
    )
