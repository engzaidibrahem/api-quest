from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Book
from .auth_utils import create_token, decode_token, extract_bearer_token


VALID_CREDENTIALS = {"username": "admin", "password": "password"}


def _validate_book_payload(data):
    title = data.get("title")
    author = data.get("author")
    year = data.get("year")

    if not title or not isinstance(title, str) or not title.strip():
        return [{"message": "title is required"}]
    if not author or not isinstance(author, str) or not author.strip():
        return [{"message": "author is required"}]
    if year is None or not isinstance(year, int) or isinstance(year, bool):
        return [{"message": "year is required and must be a number"}]
    return None


@api_view(["GET"])
def ping(request):
    return Response({"success": True}, status=status.HTTP_200_OK)


@api_view(["POST"])
def echo(request):
    return Response(request.data, status=status.HTTP_200_OK)


@api_view(["POST"])
def auth_token(request):
    username = request.data.get("username")
    password = request.data.get("password")

    if username != VALID_CREDENTIALS["username"] or password != VALID_CREDENTIALS["password"]:
        return Response(
            {"message": "Invalid credentials"},
            status=status.HTTP_401_UNAUTHORIZED,
        )

    token = create_token(username)
    return Response({"token": token}, status=status.HTTP_200_OK)


@api_view(["GET", "POST"])
def books_collection(request):
    if request.method == "GET":
        token = extract_bearer_token(request)
        if not token:
            return Response(
                [{"message": "No token"}],
                status=status.HTTP_401_UNAUTHORIZED,
            )
        try:
            decode_token(token)
        except Exception:
            return Response(
                [{"message": "Unauthorized"}],
                status=status.HTTP_401_UNAUTHORIZED,
            )

        author = request.query_params.get("author")
        page = int(request.query_params.get("page", 1))
        limit = int(request.query_params.get("limit", 10))

        qs = Book.objects.all()
        if author:
            qs = qs.filter(author=author)

        offset = (page - 1) * limit
        books = qs[offset : offset + limit]
        return Response([book.to_dict() for book in books], status=status.HTTP_200_OK)

    # POST /books
    errors = _validate_book_payload(request.data)
    if errors:
        return Response(errors, status=status.HTTP_400_BAD_REQUEST)

    book = Book.objects.create(
        title=request.data["title"].strip(),
        author=request.data["author"].strip(),
        year=request.data["year"],
    )
    return Response(book.to_dict(), status=status.HTTP_201_CREATED)


@api_view(["GET", "PUT", "DELETE"])
def book_detail(request, book_id):
    try:
        pk = int(book_id)
        book = Book.objects.get(pk=pk)
    except (Book.DoesNotExist, ValueError, TypeError):
        return Response(
            {"message": "Book not found"},
            status=status.HTTP_404_NOT_FOUND,
        )

    if request.method == "GET":
        return Response(book.to_dict(), status=status.HTTP_200_OK)

    if request.method == "PUT":
        errors = _validate_book_payload(request.data)
        if errors:
            return Response(errors, status=status.HTTP_400_BAD_REQUEST)

        book.title = request.data["title"].strip()
        book.author = request.data["author"].strip()
        book.year = request.data["year"]
        book.save()
        return Response(book.to_dict(), status=status.HTTP_200_OK)

    # DELETE
    book.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)