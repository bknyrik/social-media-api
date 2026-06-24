from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin
from django.contrib.auth import get_user_model
from django.contrib import admin
from django.utils.translation import gettext as _

from content.models import (
    Profile,
    Hashtag,
    Comment,
    Post,
    Like
)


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
    )
    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": ("email", "password1", "password2")
            },
        ),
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
    list_filter = ("marital_status", "gender")


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_filter = ("created_at",)
    inlines = (CommentInline,)


admin.site.register(Hashtag)
admin.site.register(Comment, list_display=("profile", "content", "post"))
admin.site.register(Like, list_display=("profile", "post"))
