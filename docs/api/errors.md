# Errors

All exceptions raised by the library.

## Base Exception

::: kickpy.errors.KickpyException

## Argument Errors

::: kickpy.errors.MissingArgument

::: kickpy.errors.NoClientId

::: kickpy.errors.NoClientSecret

## HTTP Errors

Every HTTP error exposes `status`, the API `message`, and `code`, a machine-readable error code some endpoints return (for example `CHANNEL_IS_NOT_LIVE` from `create_ad_break()`).

::: kickpy.errors.HTTPException

::: kickpy.errors.BadRequest

::: kickpy.errors.Unauthorized

::: kickpy.errors.Forbidden

::: kickpy.errors.NotFound

::: kickpy.errors.Conflict

::: kickpy.errors.Ratelimited

::: kickpy.errors.InternalServerError
