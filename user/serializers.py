from django.contrib.auth import get_user_model
from rest_framework import serializers

from user.models import (
    Profile,
    Post,
    Like,
    Hashtag,
    Comment
)


User = get_user_model()


class CurrentUserProfileDefault(serializers.CurrentUserDefault):

    def __call__(self, serializer_field: serializers.Field) -> Profile:
        return super().__call__(serializer_field).profile


class HashtagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hashtag
        fields = ("id", "name")


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = (
            "id",
            "email",
            "password",
        )
        extra_kwargs = {
            "password": {
                "min_length": 8,
                "style": {"input_type": "password"},
                "write_only": True,
                "trim_whitespace": False,
            }
        }

    def create(self, validated_data: dict) -> User:
        return User.objects.create_user(**validated_data)

    def update(self, instance: User, validated_data: dict) -> User:
        password = self.validated_data.pop("password")
        user = super().update(instance, validated_data)

        if password:
            user.set_password(password)

        user.save()
        return user


class ProfileSerializer(serializers.ModelSerializer):
    user = serializers.HiddenField(
        default=serializers.CurrentUserDefault()
    )

    class Meta:
        model = Profile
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
        model = Comment
        fields = ("id", "content", "post", "profile")


class CommentListRetrieveSerializer(CommentSerializer):
    post = serializers.StringRelatedField()
    profile = serializers.StringRelatedField()


class PostSerializer(serializers.ModelSerializer):
    profile = serializers.HiddenField(
        default=CurrentUserProfileDefault()
    )

    class Meta:
        model = Post
        fields = (
            "id",
            "title",
            "content",
            "created_at",
            "image",
            "hashtags",
            "profile"
        )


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
        model = Like
        fields = ("id", "post", "profile")


class LikeListSerializer(LikeSerializer):
    post = serializers.StringRelatedField()
