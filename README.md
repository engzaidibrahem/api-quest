# API Quest – Desent Backend Challenge (Django)

REST API for the [Desent API Quest](https://desent.io/coding-test-backend).

## Endpoints

| Method | Path | Notes |
|--------|------|--------|
| GET | `/ping` | Health check |
| POST | `/echo` | Echoes JSON body |
| POST | `/auth/token` | Body: `{"username":"admin","password":"password"}` |
| GET | `/books` | Requires `Authorization: Bearer <token>` · supports `?author=` `?page=` `?limit=` |
| POST | `/books` | Body: `{"title","author","year"}` |
| GET | `/books/:id` | |
| PUT | `/books/:id` | |
| DELETE | `/books/:id` | |

## Local run

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Test: `http://127.0.0.1:8000/ping`

## Deploy (Render)

1. Push this repo to GitHub
2. Create a **Web Service** on [render.com](https://render.com)
3. Build: `pip install -r requirements.txt && python manage.py migrate --noinput && python manage.py collectstatic --noinput`
4. Start: `gunicorn config.wsgi:application --bind 0.0.0.0:$PORT`
5. Paste the public URL into Desent → **Start Quest**

## Auth credentials

- Username: `admin`
- Password: `password`
