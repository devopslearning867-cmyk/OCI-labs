from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from services.app_audit_store import append_app_audit
from .serializers import LoginSerializer
from .services import AuthService


class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        username = serializer.validated_data["username"]
        password = serializer.validated_data["password"]

        try:
            result = AuthService.login_with_password(username, password)
            append_app_audit(
                event_name="LOGIN_SUCCESS",
                actor_username=username,
                created_username=username,
                event_type="APPLICATION_LOGIN",
                actions_performed_by_user="User login success",
                application_access_logs="SUCCESS",
            )
            return Response(result, status=status.HTTP_200_OK)
        except Exception:
            append_app_audit(
                event_name="LOGIN_FAILED",
                actor_username=username,
                created_username=username,
                event_type="APPLICATION_LOGIN",
                actions_performed_by_user="User login failed",
                application_access_logs="FAILED",
            )
            raise


class MeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        return Response(
            {
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "first_name": user.first_name,
                "last_name": user.last_name,
            },
            status=status.HTTP_200_OK,
        )