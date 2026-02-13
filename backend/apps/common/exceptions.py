import logging
from django.conf import settings
from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status

logger = logging.getLogger(__name__)


def standard_exception_handler(exc, context):
    response = exception_handler(exc, context)

    if response is None:
        logger.error(
            f"CRASH in {context['view'].__class__.__name__}: {exc}", exc_info=True
        )
        message = str(exc) if settings.DEBUG else "A server error occurred."
        return Response(
            {"status": "error", "type": exc.__class__.__name__, "message": message},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )
    formatted_data = {
        "status": "failure",
        "status_code": response.status_code,
        "errors": response.data,
    }
    response.data = formatted_data
    return response



