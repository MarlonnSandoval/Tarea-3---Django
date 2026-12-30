from django.db import models

# Create your models here.
class User(models.Model):
    username = models.CharField(max_length=100)
    age = models.IntegerField()

    class Meta:
        db_table = "users"
        managed = False


class StreamerReaction(models.Model):
    user_id = models.IntegerField()
    streamer_id = models.CharField(max_length=100)
    streamer_login = models.CharField(max_length=100)
    reaction = models.CharField(max_length=20)

    class Meta:
        db_table = "streamer_reactions"
        managed = False


class Playlist(models.Model):
    user_id = models.IntegerField()
    name = models.CharField(max_length=150)
    description = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "playlists"
        managed = False


class PlaylistStreamer(models.Model):
    playlist_id = models.IntegerField()
    streamer_id = models.CharField(max_length=100)
    streamer_login = models.CharField(max_length=100)
    position = models.IntegerField(default=1)
    added_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "playlist_streamers"
        managed = False