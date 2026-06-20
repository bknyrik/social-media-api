from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin
from django.contrib.auth import get_user_model
from django.contrib import admin

from user.models import (
    Profile,
)


class ProfileInline(admin.TabularInline):
    model = Profile
    extra = 1


@admin.register(get_user_model())
class UserAdmin(DjangoUserAdmin):
    fieldsets = DjangoUserAdmin.fieldsets + (
        ("Contacts", {"fields": ("followers", "followings")}),
    )
    add_fieldsets = DjangoUserAdmin.add_fieldsets + (
        ("Contacts", {"fields": ("followers", "followings")}),
    )
    inlines = (ProfileInline,)


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "birth_date", "bio", "marital_status", "gender")
