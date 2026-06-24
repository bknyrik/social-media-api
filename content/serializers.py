from rest_framework import serializers

from user import models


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
