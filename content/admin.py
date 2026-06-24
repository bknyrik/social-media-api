from django.contrib import admin

from content import models


class ProfileInline(admin.TabularInline):
    model = models.Profile
    extra = 1


class CommentInline(admin.TabularInline):
    model = models.Comment
    extra = 1


@admin.register(models.Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = (
        "username",
        "birth_date",
        "bio",
        "marital_status",
        "gender"
    )
    list_filter = ("marital_status", "gender")


@admin.register(models.Post)
class PostAdmin(admin.ModelAdmin):
    list_filter = ("created_at",)
    inlines = (CommentInline,)


@admin.register(models.Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("profile", "content", "post")


@admin.register(models.Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = ("profile", "post")


admin.site.register(models.Hashtag)
