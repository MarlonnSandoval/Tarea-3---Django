from django.shortcuts import render
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from .models import Playlist, PlaylistStreamer, StreamerReaction, User
from .serializers import (
    PlaylistCreateSerializer,
    PlaylistStreamerAddSerializer,
    ReactionInputSerializer,
    UserSerializer,
)
from .twitch_service import get_twitch_streamer

# Create your views here.
@api_view(["GET"])
def health(request):
    return Response({"message": "API Django Twitch activa"})


@api_view(["GET", "POST"])
def users_collection(request):
    if request.method == "GET":
        users = User.objects.all()
        return Response(UserSerializer(users, many=True).data)

    serializer = UserSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    user = User.objects.create(**serializer.validated_data)
    return Response(UserSerializer(user).data, status=status.HTTP_201_CREATED)


@api_view(["GET", "PUT", "DELETE"])
def user_detail(request, user_id: int):
    user = get_object_or_404(User, id=user_id)

    if request.method == "GET":
        return Response(UserSerializer(user).data)

    if request.method == "PUT":
        serializer = UserSerializer(user, data=request.data, partial=True)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        serializer.save()
        return Response(serializer.data)

    user.delete()
    return Response({"message": "User deleted successfully"})


@api_view(["GET"])
def twitch_streamer_view(request, login: str):
    data = get_twitch_streamer(login)
    if "error" in data:
        return Response({"detail": data["error"]}, status=status.HTTP_404_NOT_FOUND)
    return Response(data)


@api_view(["POST"])
def save_reaction(request):
    serializer = ReactionInputSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    payload = serializer.validated_data
    get_object_or_404(User, id=payload["user_id"])

    streamer = get_twitch_streamer(payload["streamer_login"])
    if "error" in streamer:
        return Response({"detail": streamer["error"]}, status=status.HTTP_404_NOT_FOUND)

    reaction_obj, _ = StreamerReaction.objects.update_or_create(
        user_id=payload["user_id"],
        streamer_id=streamer["id"],
        defaults={
            "streamer_login": streamer["login"],
            "reaction": payload["reaction"],
        },
    )

    return Response(
        {
            "message": "Reaction saved successfully",
            "id": reaction_obj.id,
            "user_id": reaction_obj.user_id,
            "streamer_id": reaction_obj.streamer_id,
            "streamer_login": reaction_obj.streamer_login,
            "reaction": reaction_obj.reaction,
        },
        status=status.HTTP_201_CREATED,
    )


@api_view(["GET"])
def user_reactions(request, user_id: int):
    rows = StreamerReaction.objects.filter(user_id=user_id).values(
        "id", "user_id", "streamer_id", "streamer_login", "reaction"
    )
    return Response(list(rows))


@api_view(["POST"])
def create_playlist(request):
    serializer = PlaylistCreateSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    payload = serializer.validated_data
    get_object_or_404(User, id=payload["user_id"])

    playlist = Playlist.objects.create(
        user_id=payload["user_id"],
        name=payload["name"],
        description=payload.get("description"),
    )
    return Response(
        {
            "message": "Playlist created successfully",
            "id": playlist.id,
            "user_id": playlist.user_id,
            "name": playlist.name,
            "description": playlist.description,
        },
        status=status.HTTP_201_CREATED,
    )


@api_view(["POST"])
def add_streamer_to_playlist(request):
    serializer = PlaylistStreamerAddSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    payload = serializer.validated_data
    playlist = get_object_or_404(Playlist, id=payload["playlist_id"])

    streamer = get_twitch_streamer(payload["streamer_login"])
    if "error" in streamer:
        return Response({"detail": streamer["error"]}, status=status.HTTP_404_NOT_FOUND)

    item = PlaylistStreamer.objects.create(
        playlist_id=playlist.id,
        streamer_id=streamer["id"],
        streamer_login=streamer["login"],
        position=payload["position"],
    )
    return Response(
        {
            "message": "Streamer added to playlist",
            "id": item.id,
            "playlist_id": item.playlist_id,
            "streamer_id": item.streamer_id,
            "streamer_login": item.streamer_login,
            "position": item.position,
        },
        status=status.HTTP_201_CREATED,
    )


@api_view(["GET"])
def user_playlists(request, user_id: int):
    playlists = list(
        Playlist.objects.filter(user_id=user_id).values(
            "id", "user_id", "name", "description", "created_at"
        )
    )
    for pl in playlists:
        streamers = list(
            PlaylistStreamer.objects.filter(playlist_id=pl["id"])
            .order_by("position")
            .values("streamer_id", "streamer_login", "position", "added_at")
        )
        pl["streamers"] = streamers

    return Response(playlists)