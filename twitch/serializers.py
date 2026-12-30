from rest_framework import serializers
from .models import User


class UserSerializer(serializers.ModelSerializer):
    age = serializers.IntegerField(min_value=0, max_value=120)

    class Meta:
        model = User
        fields = ["id", "username", "age"]


class ReactionInputSerializer(serializers.Serializer):
    user_id = serializers.IntegerField(min_value=1)
    streamer_login = serializers.CharField(max_length=100)
    reaction = serializers.ChoiceField(choices=["like", "dislike"])


class PlaylistCreateSerializer(serializers.Serializer):
    user_id = serializers.IntegerField(min_value=1)
    name = serializers.CharField(max_length=150)
    description = serializers.CharField(required=False, allow_null=True, allow_blank=True)


class PlaylistStreamerAddSerializer(serializers.Serializer):
    playlist_id = serializers.IntegerField(min_value=1)
    streamer_login = serializers.CharField(max_length=100)
    position = serializers.IntegerField(min_value=1, default=1)