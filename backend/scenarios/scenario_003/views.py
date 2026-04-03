from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .service import Scenario003Service


class Scenario003LaunchView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        result = Scenario003Service.launch(
            app_user_id=request.user.id,
            app_username=request.user.username,
        )
        return Response(result)


class Scenario003StatusView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        result = Scenario003Service.status(
            app_user_id=request.user.id,
        )
        return Response(result)


class Scenario003ValidateView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        result = Scenario003Service.validate(
            app_user_id=request.user.id,
        )
        return Response(result)


class Scenario003TerminateView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        result = Scenario003Service.terminate(
            app_user_id=request.user.id,
        )
        return Response(result)