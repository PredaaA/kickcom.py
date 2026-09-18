from dataclasses import dataclass, field
from datetime import datetime

from kickpy.models.categories import Category
from kickpy.utils import parse_datetime


@dataclass(slots=True)
class LiveStream:
    """Represents a Kick.com livestream from the deprecated v1 endpoint.

    Use :class:`LiveStreamV2` with ``KickClient.fetch_livestreams_v2()`` or
    ``KickClient.fetch_user_livestreams()`` instead.
    """

    broadcaster_user_id: int
    category: Category
    channel_id: int
    custom_tags: list[str]
    has_mature_content: bool
    language: str
    slug: str
    started_at: datetime
    stream_title: str
    thumbnail: str
    viewer_count: int
    profile_picture: str | None = None

    def __post_init__(self) -> None:
        self.category = Category(**self.category)
        self.started_at = datetime.fromisoformat(self.started_at)


@dataclass(slots=True)
class LiveStreamUser:
    """Represents the broadcaster of a v2 livestream."""

    id: int
    username: str
    profile_picture: str


@dataclass(slots=True)
class LiveStreamChannel:
    """Represents the channel of a v2 livestream."""

    slug: str


@dataclass(slots=True)
class LiveStreamV2:
    """Represents a Kick.com livestream from the v2 livestreams endpoints."""

    id: str
    broadcaster_user: LiveStreamUser
    category: Category
    channel: LiveStreamChannel
    has_mature_content: bool
    language_code: str
    started_at: datetime
    thumbnail: str
    title: str
    viewer_count: int
    """Will be 0 if the streamer has opted not to share their viewer count."""
    tags: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        if isinstance(self.broadcaster_user, dict):
            self.broadcaster_user = LiveStreamUser(**self.broadcaster_user)
        if isinstance(self.category, dict):
            self.category = Category(**self.category)
        if isinstance(self.channel, dict):
            self.channel = LiveStreamChannel(**self.channel)
        self.started_at = parse_datetime(self.started_at)
        self.tags = list(self.tags) if self.tags else []

    @property
    def broadcaster_user_id(self) -> int:
        """Shortcut for ``broadcaster_user.id``."""
        return self.broadcaster_user.id

    @property
    def slug(self) -> str:
        """Shortcut for ``channel.slug``."""
        return self.channel.slug
