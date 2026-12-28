from __future__ import annotations

from django.contrib.auth import get_user
from django.contrib.sessions.middleware import SessionMiddleware
from django.http import HttpRequest, HttpResponse
from django.test import Client


def test_request_session() -> None:
    def get_response(request: HttpRequest, /) -> HttpResponse:
        return HttpResponse()

    request = HttpRequest()
    SessionMiddleware(get_response).process_request(request)
    get_user(request)


def test_client_session() -> None:
    get_user(Client())
