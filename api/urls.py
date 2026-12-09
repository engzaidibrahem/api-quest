from django.urls import path

from . import views

urlpatterns = [
    path("ping", views.ping),
    path("echo", views.echo),
    path("auth/token", views.auth_token),
    path("books", views.books_collection),
    path("books/<str:book_id>", views.book_detail),
]