from django.db import DatabaseError, connections
from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.response import Response


@api_view(["GET"])
@authentication_classes([])
@permission_classes([])
def live(request):
    return Response({"status": "alive"})


@api_view(["GET"])
@authentication_classes([])
@permission_classes([])
def ready(request):
    try:
        for alias in ("default", "control"):
            with connections[alias].cursor() as cursor:
                cursor.execute("SELECT 1")
                cursor.fetchone()
    except DatabaseError:
        return Response({"status": "unavailable"}, status=503)

    return Response({"status": "ready"})
