from dataclasses import dataclass, field
from datetime import datetime

from kickpy.utils import parse_datetime


@dataclass(slots=True)
class AdBreak:
    """Represents an ad break that was accepted by Kick."""

    id: str
    remaining_ad_breaks: int


@dataclass(slots=True)
class AdBreakLimits:
    """Represents how many ad breaks can be run over a period of time."""

    max: int
    period_seconds: int


@dataclass(slots=True)
class AdBreakStatusItem:
    """Represents a single ad break in the ad break status of a channel."""

    id: str
    status: str
    source: str
    break_duration_seconds: int
    created_at: datetime

    def __post_init__(self) -> None:
        self.created_at = parse_datetime(self.created_at)


@dataclass(slots=True)
class AdBreakStatus:
    """Represents the ad break status of the authenticated broadcaster channel."""

    opted_in: bool
    ads_blocked: bool
    auto_ads_active: bool
    remaining_ad_breaks: int
    limits: AdBreakLimits | None = None
    ad_breaks: list[AdBreakStatusItem] = field(default_factory=list)

    def __post_init__(self) -> None:
        if isinstance(self.limits, dict):
            self.limits = AdBreakLimits(**self.limits)
        self.ad_breaks = [
            AdBreakStatusItem(**item) if isinstance(item, dict) else item
            for item in (self.ad_breaks or [])
        ]
