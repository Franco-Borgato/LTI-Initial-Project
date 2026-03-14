from django.db import connection, OperationalError
from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(['GET'])
def health_check(request):
    """
    Simple health-check endpoint.
    Returns database connectivity status.
    """
    db_status = 'connected'
    try:
        connection.ensure_connection()
    except OperationalError:
        db_status = 'unavailable'

    return Response({
        'status': 'ok',
        'service': 'django',
        'database': db_status,
        'version': '0.1.0',
    })
