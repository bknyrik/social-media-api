from django.contrib.auth import get_user_model
from rest_framework import serializers


User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = (
            "id",
            "username",
            "first_name",
            "last_name",
            "email",
            "password",
            "profile"
        )


class RegisterUserSerializer(UserSerializer):
    class Meta(UserSerializer.Meta):
        fields = ("email", "password")
        extra_kwargs = {
            "email": {"required": True},
            "password": {
                "style": {"input_type": "password"},
                "write_only": True,
                "trim_whitespace": False,
            }
        }

    def create(self, validated_data: dict) -> User:
        email = validated_data.get("email")
        data = {
            "username": email[:email.index("@")],
            **validated_data
        }

        return User.objects.create_user(**data)
