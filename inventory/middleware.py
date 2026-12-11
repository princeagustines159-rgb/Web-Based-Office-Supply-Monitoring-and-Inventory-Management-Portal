import os

from django.http import HttpResponse

ALLOWED_ORIGINS = {
    "http://127.0.0.1:8080",
    "http://localhost:8080",
    "http://127.0.0.1:5173",
    "http://localhost:5173",
}
class CorsMiddleware:
    """Allow the configured React origins to call the API.

    Local development origins remain enabled; deployments can provide
    additional origins with CORS_ALLOWED_ORIGINS.
    """

    def __init__(self, get_response):
        self.get_response = get_response
        self.allowed_origins = ALLOWED_ORIGINS | {
            origin.strip().rstrip("/")
            for origin in os.environ.get("CORS_ALLOWED_ORIGINS", "").split(",")
            if origin.strip()
        }

    def __call__(self, request):
        origin = request.headers.get("Origin", "").rstrip("/")
        if request.method == "OPTIONS" and origin in self.allowed_origins:
            response = HttpResponse(status=204)
        else:
            response = self.get_response(request)
        if origin in self.allowed_origins:
            response["Access-Control-Allow-Origin"] = origin
            response["Access-Control-Allow-Headers"] = "Authorization, Content-Type"
            response["Access-Control-Allow-Methods"] = "GET, POST, PATCH, DELETE, OPTIONS"
            response["Vary"] = "Origin"
        return response
