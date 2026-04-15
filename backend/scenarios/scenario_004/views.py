from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .service import Scenario004Service


class Scenario004CreateView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        result = Scenario004Service.create_service_user()
        return Response(result)