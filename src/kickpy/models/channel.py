from dataclasses import dataclass

from .categories import Category
from .stream import Stream


@dataclass(slots=True)
class Channel:
    """Represents a Kick.com channel."""

    active_subscribers_count: int
    """Active subscribers, including gifted subscriptions."""
    canceled_subscribers_count: int
    broadcaster_user_id: int
    slug: str
    channel_description: str
    banner_picture: str
    stream: Stream
    stream_title: str
    category: Category
    active_gifted_subscribers_count: int = 0
    """Active gifted subscriptions, a subset of ``active_subscribers_count``."""

    def __post_init__(self) -> None:
        self.stream = Stream(**self.stream)
        self.category = Category(**self.category)
