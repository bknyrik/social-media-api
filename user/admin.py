from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin
from django.contrib.auth import get_user_model
from django.contrib import admin
from django.utils.translation import gettext as _

from content.models import (
    Hashtag,
    Comment,
    Like
)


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


admin.site.register(Hashtag)
admin.site.register(Comment, list_display=("profile", "content", "post"))
admin.site.register(Like, list_display=("profile", "post"))
