create database twitch

CREATE TABLE users (
id INT AUTO_INCREMENT PRIMARY KEY,
username VARCHAR(100),
age INT,
created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE streamers (
streamer_id VARCHAR(50) PRIMARY KEY,
login VARCHAR(100),
display_name VARCHAR(120),
title VARCHAR(255),
stream_language VARCHAR(20),
game_id VARCHAR(50),
updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE streamer_reactions (
id INT AUTO_INCREMENT PRIMARY KEY,
user_id INT,
streamer_id VARCHAR(50),
streamer_login VARCHAR(100),
reaction ENUM('like', 'dislike'),
created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
UNIQUE KEY uq_user_streamer (user_id, streamer_id),
CONSTRAINT fk_reactions_user
FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

CREATE TABLE playlists (
id INT AUTO_INCREMENT PRIMARY KEY,
user_id INT,
name VARCHAR(120),
description VARCHAR(255) NULL,
created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
CONSTRAINT fk_playlists_user
FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

CREATE TABLE playlist_streamers (
id INT AUTO_INCREMENT PRIMARY KEY,
playlist_id INT,
streamer_id VARCHAR(50),
streamer_login VARCHAR(100),
position INT DEFAULT 1,
added_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
UNIQUE KEY uq_playlist_streamer (playlist_id, streamer_id),
CONSTRAINT fk_items_playlist
FOREIGN KEY (playlist_id) REFERENCES playlists(id) ON DELETE CASCADE
);