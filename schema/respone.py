from typing import Any


def response(
    status_code: int,
    message: str,
    data: Any = None,
    error: str = None
):
    return {
        "statusCode": status_code,
        "error": error,
        "message": message,
        "data": data
    }