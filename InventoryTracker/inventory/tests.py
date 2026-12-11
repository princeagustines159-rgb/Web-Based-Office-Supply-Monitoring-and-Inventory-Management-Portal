import os
from unittest.mock import patch

from django.http import HttpResponse
from django.test import RequestFactory, SimpleTestCase

from .middleware import CorsMiddleware


class CorsMiddlewareTests(SimpleTestCase):
    def test_allows_preflight_from_configured_frontend(self):
        origin = "https://office-supply-portal.vercel.app"
        request = RequestFactory().options("/api/health/", HTTP_ORIGIN=origin)
        with patch.dict(os.environ, {"CORS_ALLOWED_ORIGINS": origin}):
            middleware = CorsMiddleware(lambda _request: HttpResponse())
            response = middleware(request)

        self.assertEqual(response.status_code, 204)
        self.assertEqual(response["Access-Control-Allow-Origin"], origin)

    def test_does_not_grant_unconfigured_origin(self):
        request = RequestFactory().options(
            "/api/health/",
            HTTP_ORIGIN="https://untrusted.example",
        )
        with patch.dict(os.environ, {"CORS_ALLOWED_ORIGINS": "https://office-supply-portal.vercel.app"}):
            middleware = CorsMiddleware(lambda _request: HttpResponse())
            response = middleware(request)

        self.assertNotIn("Access-Control-Allow-Origin", response)
