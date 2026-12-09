import jwt
from django.conf import settings


def create_token(username: str) -> str:
    return jwt.encode(
        {"username": username},
        settings.JWT_SECRET,
        algorithm="HS256",
    )


def decode_token(token: str):
    return jwt.decode(token, settings.JWT_SECRET, algorithms=["HS256"])


def extract_bearer_token(request):
    auth_header = request.headers.get("Authorization", "")
    if not auth_header or len(auth_header) < 8:
        return None
    if not auth_header.startswith("Bearer "):
        return None
    return auth_header[7:]