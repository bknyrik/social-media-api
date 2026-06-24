from django.utils.translation import gettext as _
from rest_framework import serializers

from content import models


class CurrentUserProfileDefault(serializers.CurrentUserDefault):

    def __call__(self, serializer_field: serializers.Field) -> models.Profile:
        return super().__call__(serializer_field).profile


class HashtagSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Hashtag
        fields = ("id", "name")


class ProfileSerializer(serializers.ModelSerializer):
    user = serializers.HiddenField(
        default=serializers.CurrentUserDefault()
    )

    class Meta:
        model = models.Profile
        fields = (
            "id",
            "username",
            "first_name",
            "last_name",
            "birth_date",
            "bio",
            "gender",
            "marital_status",
            "image",
            "created_at",
            "followings",
            "user"
        )


class ProfileListRetrieveSerializer(ProfileSerializer):
    gender = serializers.StringRelatedField(source="get_gender_display")
    marital_status = serializers.StringRelatedField(
        source="get_marital_status_display"
    )
    followings = serializers.StringRelatedField(many=True)
    followers = serializers.StringRelatedField(many=True)

    class Meta(ProfileSerializer.Meta):
        fields = ProfileSerializer.Meta.fields + ("followers",)


class CommentSerializer(serializers.ModelSerializer):
    profile = serializers.HiddenField(
        default=CurrentUserProfileDefault()
    )

    class Meta:
        model = models.Comment
        fields = ("id", "content", "post", "profile")


class CommentListRetrieveSerializer(CommentSerializer):
    post = serializers.StringRelatedField()
    profile = serializers.StringRelatedField()


class PostSerializer(serializers.ModelSerializer):
    profile = serializers.HiddenField(
        default=CurrentUserProfileDefault()
    )

    class Meta:
        model = models.Post
        fields = (
            "id",
            "title",
            "content",
            "created_at",
            "hashtags",
            "profile"
        )
        extra_kwargs = {
            "created_at": {"label": _("Creation date")}
        }


class PostUpdateSerializer(PostSerializer):
    class Meta(PostSerializer.Meta):
        extra_kwargs = {
            "created_at": {"read_only": True}
        }


class PostListRetrieveSerializer(PostSerializer):
    hashtags = serializers.StringRelatedField(
        read_only=True,
        many=True
    )
    likes = serializers.IntegerField(
        read_only=True,
        source="likes.count"
    )
    comments = serializers.IntegerField(
        read_only=True,
        source="comments.count"
    )
    profile = serializers.StringRelatedField()

    class Meta(PostSerializer.Meta):
        fields = PostSerializer.Meta.fields + ("likes", "comments")


class LikeSerializer(serializers.ModelSerializer):
    profile = serializers.HiddenField(
        default=CurrentUserProfileDefault()
    )

    class Meta:
        model = models.Like
        fields = ("id", "post", "profile")


class LikeListSerializer(LikeSerializer):
    post = serializers.StringRelatedField()
