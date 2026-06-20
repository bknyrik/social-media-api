from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin
from django.contrib.auth import get_user_model
from django.contrib import admin


@admin.register(get_user_model())
class UserAdmin(DjangoUserAdmin):
    fieldsets = DjangoUserAdmin.fieldsets + (
        ("Contacts", {"fields": ("followers", "followings")}),
    )
    add_fieldsets = DjangoUserAdmin.add_fieldsets + (
        ("Contacts", {"fields": ("followers", "followings")}),
    )
