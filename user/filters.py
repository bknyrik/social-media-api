from django_filters.rest_framework import FilterSet
from django_filters import filters

from user import models


class ProfileFilterSet(FilterSet):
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
        label="Filter by birth date"
    )
