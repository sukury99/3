from ninja import NinjaAPI
from ninja.security import HttpBearer
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token

class GlobalAuth(HttpBearer):
    def authenticate(self, request, token):
        token_obj = Token.objects.get(key=token)
        user = token_obj.user
        request.user = user
        if user.is_superuser:
            request.auth_role = "superuser"
        elif user.is_staff:
            request.auth_role = "staff"
        return token

api = NinjaAPI()

from films.api import router as films_router
from myapp.api import router as books_router

api.add_router("/films/", films_router)
api.add_router("/books/", books_router)