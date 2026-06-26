from django.contrib import admin

from content import models


class CommentInline(admin.TabularInline):
    model = models.Comment
    extra = 1


class LikeInline(admin.TabularInline):
    model = models.Like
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
    search_fields = ("username",)


@admin.register(models.Post)
class PostAdmin(admin.ModelAdmin):
    list_filter = ("creation_date",)
    inlines = (CommentInline, LikeInline)
    search_fields = ("title",)
    exclude = ("creation_date",)

@admin.register(models.Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("profile", "content", "post")
    search_fields = ("post__title",)


@admin.register(models.Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = ("profile", "post")
    search_fields = ("post__title",)


admin.site.register(models.Hashtag)
admin.site.register(models.PostJSON)
