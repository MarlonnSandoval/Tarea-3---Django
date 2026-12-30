from django.urls import path
from . import views

urlpatterns = [
    path("", views.health),
    path("users/", views.users_collection),
    path("users/<int:user_id>/", views.user_detail),
    path("twitch/<str:login>/", views.twitch_streamer_view),
    path("reactions/", views.save_reaction),
    path("reactions/<int:user_id>/", views.user_reactions),
    path("playlists/", views.create_playlist),
    path("playlists/streamers/", views.add_streamer_to_playlist),
    path("playlists/user/<int:user_id>/", views.user_playlists),
]