import os
import requests

TWITCH_TOKEN_URL = os.getenv("TWITCH_TOKEN_URL", "http://localhost:8080/auth/token")
TWITCH_USER_URL = os.getenv("TWITCH_USER_URL", "http://localhost:8080/mock/users")


def get_token(client_id: str, client_secret: str) -> str:
    response = requests.post(
        TWITCH_TOKEN_URL,
        params={
            "client_id": client_id,
            "client_secret": client_secret,
            "grant_type": "client_credentials",
        },
        timeout=15,
    )
    response.raise_for_status()
    return response.json()["access_token"]


def get_twitch_streamer(login: str) -> dict:
    client_id = os.getenv("TWITCH_CLIENT_ID", "")
    client_secret = os.getenv("TWITCH_CLIENT_SECRET", "")

    if not client_id or not client_secret:
        return {"error": "Missing Twitch credentials in environment"}

    try:
        token = get_token(client_id, client_secret)
        headers = {
            "Client-Id": client_id,
            "Authorization": f"Bearer {token}",
        }
        response = requests.get(
            TWITCH_USER_URL,
            headers=headers,
            params={"login": login},
            timeout=15,
        )
        if response.status_code != 200:
            return {"error": "Streamer not found"}

        data = response.json().get("data", [])
        if not data:
            return {"error": "Streamer not found"}

        streamer = data[0]
        return {
            "id": streamer.get("id"),
            "login": streamer.get("login"),
            "display_name": streamer.get("display_name"),
            "description": streamer.get("description"),
        }
    except requests.exceptions.RequestException as exc:
        return {"error": str(exc)}