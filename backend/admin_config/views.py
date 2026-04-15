from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from services.admin_config_auth_service import login_admin, validate_admin_token
from services.runtime_config_service import get_settings_payload, save_settings


class AdminConfigLoginView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        username = request.data.get("username", "")
        password = request.data.get("password", "")

        token = login_admin(username, password)
        if not token:
            return Response(
                {"detail": "Invalid admin username or password."},
                status=status.HTTP_401_UNAUTHORIZED,
            )

        return Response(
            {
                "success": True,
                "admin_token": token,
            },
            status=status.HTTP_200_OK,
        )


class AdminConfigSettingsView(APIView):
    permission_classes = [IsAuthenticated]

    def _is_admin_allowed(self, request):
        token = request.headers.get("X-Admin-Config-Token", "")
        return validate_admin_token(token)

    def get(self, request):
        if not self._is_admin_allowed(request):
            return Response(
                {"detail": "Admin access denied."},
                status=status.HTTP_403_FORBIDDEN,
            )

        return Response(get_settings_payload(), status=status.HTTP_200_OK)

    def post(self, request):
        if not self._is_admin_allowed(request):
            return Response(
                {"detail": "Admin access denied."},
                status=status.HTTP_403_FORBIDDEN,
            )

        updated_payload = save_settings(request.data)
        return Response(updated_payload, status=status.HTTP_200_OK)