import json
from datetime import datetime
from typing import Any, Union

try:
    import orjson

    HAS_ORJSON = True
except ImportError:
    HAS_ORJSON = False


# Borrowed from discord.py
# https://github.com/Rapptz/discord.py/blob/master/discord/utils.py#L662-L674

if HAS_ORJSON:

    def json_dumps(obj: Any) -> str:
        return orjson.dumps(obj).decode("utf-8")

    json_loads = orjson.loads  # type: ignore

else:

    def json_dumps(obj: Any) -> str:
        return json.dumps(obj, separators=(",", ":"), ensure_ascii=True)

    json_loads = json.loads


def parse_datetime(value: Union[str, datetime]) -> datetime:
    """Parse an RFC 3339 timestamp as returned by Kick (``Z`` suffix supported)."""
    if isinstance(value, datetime):
        return value
    return datetime.fromisoformat(value.replace("Z", "+00:00"))
