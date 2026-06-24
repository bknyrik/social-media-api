from rest_framework import serializers

from user import models


class HashtagSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Hashtag
        fields = ("id", "name")
