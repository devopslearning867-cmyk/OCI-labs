from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .services import LabService


class LabListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        labs = LabService.list_labs()
        return Response(labs, status=status.HTTP_200_OK)


class StartLabView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, slug):
        result = LabService.start_lab(
            slug=slug,
            app_username=request.user.username,
            app_user_id=request.user.id,
        )
        return Response(result, status=status.HTTP_200_OK)


class SubmitLabView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, slug):
        result = LabService.submit_lab(
            slug=slug,
            app_user_id=request.user.id,
            app_username=request.user.username,
        )
        return Response(result, status=status.HTTP_200_OK)


class TerminateLabView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, slug):
        result = LabService.terminate_lab(
            slug=slug,
            app_user_id=request.user.id,
            app_username=request.user.username,
        )
        return Response(result, status=status.HTTP_200_OK)


class LabStatusView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, slug):
        result = LabService.get_lab_status(
            slug=slug,
            app_user_id=request.user.id,
        )
        return Response(result, status=status.HTTP_200_OK)