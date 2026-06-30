import time
from uuid import uuid4
from random import randint

from rest_framework import permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response

from .serializers import MockLoginSerializer


@api_view(["POST"])
@permission_classes([permissions.AllowAny])
def mock_login(request):
    serializer = MockLoginSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    # имитация задержки API (как реальный сервер)
    time.sleep(0.5)

    return Response(
        {
            "user_id": randint(1000, 9999),
            "access_token": str(uuid4()),
            "refresh_token": str(uuid4()),
        },
        status=status.HTTP_200_OK,
    )