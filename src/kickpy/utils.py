import json
from datetime import datetime
from typing import Any, Union

# meteorjson is the patched fork of orjson. orjson itself is never used, even when it is installed: its
# memory-safety flaws have no fix upstream (CVE-2026-111182, -111186, -111189, -120506).
try:
    import meteorjson

    HAS_METEORJSON = True
except ImportError:
    HAS_METEORJSON = False


# Borrowed from discord.py
# https://github.com/Rapptz/discord.py/blob/master/discord/utils.py#L662-L674

if HAS_METEORJSON:

    def json_dumps(obj: Any) -> str:
        return meteorjson.dumps(obj).decode("utf-8")

    json_loads = meteorjson.loads  # type: ignore

else:

    def json_dumps(obj: Any) -> str:
        return json.dumps(obj, separators=(",", ":"), ensure_ascii=True)

    json_loads = json.loads


def parse_datetime(value: Union[str, datetime]) -> datetime:
    """Parse an RFC 3339 timestamp as returned by Kick (``Z`` suffix supported)."""
    if isinstance(value, datetime):
        return value
    return datetime.fromisoformat(value.replace("Z", "+00:00"))
