from django.contrib.auth import get_user_model
from rest_framework import serializers


User = get_user_model()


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
