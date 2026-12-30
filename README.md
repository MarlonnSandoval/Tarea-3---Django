# Django_Tarea


## Introducción

Para esta tarea se migró la lógica de la entrega anterior a una API RESTful con **Django** y **Django REST Framework**, reutilizando la base de datos MySQL (`twitch`) y la integración con Twitch. Ante los inconvenientes para completar la autenticación en dos pasos en la consola real de Twitch, se mantuvo el uso de **Twitch CLI (`mock-api`)** en local para simular el flujo de token y consulta de streamers.

---

## Estructura del proyecto

Se mantuvo una arquitectura sencilla y limpia evitando carpetas vacías innecesarias, concentrando la lógica de dominio en la app `twitch/` y la configuración del proyecto en `api/`:

- `manage.py` y `requirements.txt` (dependencias base: `django`, `djangorestframework`, `requests`).
- `.env.template` y `.gitignore` (excluyendo `__pycache__/`, entornos virtuales y `.env`).
- `api/settings.py` y `api/urls.py` (carga de variables con `load_dotenv`, configuración `DATABASES` para MySQL y registro de la app `twitch`).
- `twitch/models.py`, `twitch/serializers.py`, `twitch/views.py`, `twitch/urls.py` y `twitch/twitch_service.py`.

---

## Servicio de Twitch (`twitch/twitch_service.py`)

Encapsula la autenticación y consulta contra el servidor mock de Twitch:

- `get_token(client_id, client_secret)`: solicita un token OAuth mediante `client_credentials` enviando `client_id` y `client_secret` correctamente.
- `get_twitch_streamer(login)`: verifica credenciales en entorno, obtiene el token, consulta el endpoint de usuarios con cabecera `Authorization: Bearer <token>` y devuelve `id`, `login`, `display_name` y `description` (o un diccionario con `error` ante fallos de red o respuestas no `200`).

---

## Modelos y serializadores (`twitch/models.py` y `twitch/serializers.py`)

### Modelos (`managed = False`)
Mapearon las tablas existentes en MySQL para evitar migraciones destructivas sobre la base ya creada:
- `User` (`users`): `username` y `age`.
- `StreamerReaction` (`streamer_reactions`): `user_id`, `streamer_id`, `streamer_login` y `reaction`.
- `Playlist` (`playlists`): `user_id`, `name`, `description` y `created_at`.
- `PlaylistStreamer` (`playlist_streamers`): `playlist_id`, `streamer_id`, `streamer_login`, `position` y `added_at`.

### Serializadores
- **`UserSerializer`**: valida `id`, `username` y `age` (restringida entre `0` y `120`).
- **`ReactionInputSerializer`**: valida `user_id`, `streamer_login` y `reaction` (`"like"` o `"dislike"`).
- **`PlaylistCreateSerializer`**: valida `user_id`, `name` y `description` opcional.
- **`PlaylistStreamerAddSerializer`**: valida `playlist_id`, `streamer_login` y `position` (mínimo `1`).

---

## Vistas y rutas (`twitch/views.py` y `twitch/urls.py`)

- **Estado de la API (`GET /api/`):** responde `{"message": "API Django Twitch activa"}`.
- **CRUD de usuarios (`GET/POST /api/users/`, `GET/PUT/DELETE /api/users/<user_id>/`):** consulta, crea, actualiza parcialmente y elimina registros en `users` usando el ORM de Django (consultas parametrizadas) y retornando `404` cuando el ID no existe.
- **Consulta de streamer (`GET /api/twitch/<login>/`):** invoca `get_twitch_streamer(login)` y devuelve `404` si hay error o el JSON del streamer si existe.
- **Reacciones (`POST /api/reactions/`, `GET /api/reactions/<user_id>/`):** valida usuario y streamer, crea o actualiza con `update_or_create` en `streamer_reactions` y lista las reacciones del usuario.
- **Listas de reproducción (`POST /api/playlists/`, `POST /api/playlists/streamers/`, `GET /api/playlists/user/<user_id>/`):** crea listas, valida el streamer antes de agregarlo a `playlist_streamers` y devuelve las listas del usuario con sus `streamers` ordenados por `position`.

---

## Pruebas en Postman

  ![Prueba1](assets/captura1.png)
  ![Prueba2](assets/captura2.png)
  ![Prueba3](assets/captura3.png)
  ![Prueba4](assets/captura4.png)

---

## Conclusiones y observaciones

- Reutilizar la base de datos `twitch` con `managed = False` y el ORM de Django REST Framework redujo la complejidad frente a SQL manual concatenado y permitió mantener una sola app ordenada.
- El mock local de Twitch CLI siguió siendo clave para probar el flujo completo sin bloqueo por 2FA.
- **Mejoras pendientes:** incluir `python-dotenv` y el driver MySQL correspondiente en `requirements.txt` de forma explícita, añadir caché de token OAuth para evitar pedirlo en cada consulta, agregar pruebas automáticas (`tests.py`) y documentar el script SQL de referencia.

---

## Declaración de uso de Inteligencia Artificial

Se utilizó un asistente de inteligencia artificial (Gemini) como apoyo y guía en la tarea de Django, revisar la validación, resolver dudas y mejoras de texto. Todo el código fue revisado y probado localmente con Postman.
