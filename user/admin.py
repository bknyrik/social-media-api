from typing import Iterable

from django.http import HttpRequest
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin
from django.contrib.auth import get_user_model
from django.contrib import admin
from django.utils.translation import gettext as _
from django.db.models import QuerySet

from user.models import (
    Profile,
    Hashtag,
    Comment,
    Post,
    Like
)


class MaritalStatusListFilter(admin.SimpleListFilter):
    title = _("Marital status")
    parameter_name = "marital_status"

    def lookups(
        self,
        request: HttpRequest,
        model_admin: "ProfileAdmin"
    ) -> Iterable[tuple[str, str]]:
        return tuple(Profile.MaritalStatusChoices.choices)

    def queryset(
        self,
        request: HttpRequest,
        queryset: QuerySet[Profile]
    ) -> QuerySet[Profile]:
        if self.value():
            queryset = queryset.filter(marital_status=self.value())

        return queryset


class GenderListFilter(admin.SimpleListFilter):
    title = _("Gender")
    parameter_name = "gender"

    def lookups(
        self,
        request: HttpRequest,
        model_admin: "ProfileAdmin"
    ) -> Iterable[tuple[str, str]]:
        return tuple(Profile.GenderChoices.choices)

    def queryset(
        self,
        request: HttpRequest,
        queryset: QuerySet[Profile]
    ) -> QuerySet[Profile]:
        if self.value():
            queryset = queryset.filter(gender=self.value())

        return queryset


class ProfileInline(admin.TabularInline):
    model = Profile
    extra = 1


class CommentInline(admin.TabularInline):
    model = Comment
    extra = 1


@admin.register(get_user_model())
class UserAdmin(DjangoUserAdmin):
    fieldsets = (
        (None, {"fields": ("email", "password")}),
        (
            _("Permissions"),
            {
                "fields": (
                    "is_active",
                    "is_staff",
                    "is_superuser",
                    "groups",
                    "user_permissions"
                )
            }
        ),
        (_("Important dates"), {"fields": ("last_login", "date_joined")}),
        ("Contacts", {"fields": ("followers", "followings")}),
    )
    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": ("email", "password1", "password2")
            },
        ),
        ("Contacts", {"fields": ("followers", "followings")}),
    )
    list_display = ("email", "is_staff", "is_superuser", "is_active")
    search_fields = ("email",)
    ordering = ("email",)
    inlines = (ProfileInline,)


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = (
        "username",
        "birth_date",
        "bio",
        "marital_status",
        "gender"
    )
    list_filter = (MaritalStatusListFilter, GenderListFilter)


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_filter = ("created_at",)
    inlines = (CommentInline,)


admin.site.register(Hashtag)
admin.site.register(Comment, list_display=("user", "content", "post"))
admin.site.register(Like, list_display=("user", "post"))
