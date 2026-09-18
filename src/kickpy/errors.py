from aiohttp import ClientResponse


class KickpyException(Exception):
    """Base exception class for Kickpy errors."""


class MissingArgument(KickpyException):
    """Raised when a required argument is missing."""


class NoClientId(KickpyException):
    """Raised when no client_id is provided."""


class NoClientSecret(KickpyException):
    """Raised when no client_secret is provided."""


class HTTPException(KickpyException):
    """Base exception class for HTTP errors.

    Exposes ``status``, the API ``message`` and ``code``, a machine-readable error
    code returned by some endpoints (e.g. ``CHANNEL_IS_NOT_LIVE``).
    """

    def __init__(
        self,
        response: ClientResponse | None,
        message: str | None = None,
        code: str | None = None,
    ) -> None:
        self.response: ClientResponse | None = response
        self.status: int = response.status if response is not None else 0
        self.message: str | None = message
        # Machine-readable error code returned by some endpoints (e.g. CHANNEL_IS_NOT_LIVE)
        self.code: str | None = code

        super().__init__(message)


class NotFound(HTTPException):
    """Raised when a resource is not found."""


class Unauthorized(HTTPException):
    """Raised when a request is unauthorized."""


class BadRequest(HTTPException):
    """Raised when a request is bad."""


class Forbidden(HTTPException):
    """Raised when a request is forbidden."""


class Conflict(HTTPException):
    """Raised when a request conflicts with the current state (e.g. an ad break is already active)."""


class Ratelimited(HTTPException):
    """Raised when a request is ratelimited."""

    # def __init__(self, response: ClientResponse, message: str | None, retry_after: int):
    #     super().__init__(response, message)
    #     self.retry_after: int = retry_after


class InternalServerError(HTTPException):
    """Raised when a server error occurs."""
