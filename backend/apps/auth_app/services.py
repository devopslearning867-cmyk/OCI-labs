from django.contrib.auth import authenticate
from rest_framework.exceptions import AuthenticationFailed
from rest_framework_simplejwt.tokens import RefreshToken


class AuthService:
    @staticmethod
    def build_auth_response(user):
        refresh = RefreshToken.for_user(user)

        return {
            "refresh": str(refresh),
            "access": str(refresh.access_token),
            "user": {
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "first_name": user.first_name,
                "last_name": user.last_name,
            },
        }

    @staticmethod
    def login_with_password(username, password):
        user = authenticate(username=username, password=password)

        if not user:
            raise AuthenticationFailed("Invalid username or password.")

        return AuthService.build_auth_response(user)
