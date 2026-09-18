from __future__ import annotations

from dataclasses import dataclass, field
from typing import Generic, Iterator, TypeVar, overload

T = TypeVar("T")


@dataclass
class Page(Generic[T]):
    """A single page of results from a cursor-paginated endpoint.

    Behaves like a read-only list of ``items`` (iteration, ``len()``, indexing and
    truthiness all work). Pass ``next_cursor`` back to the same method as its
    ``cursor`` argument to fetch the following page. ``next_cursor`` is ``None``
    when there are no more pages.
    """

    items: list[T] = field(default_factory=list)
    next_cursor: str | None = None

    def __post_init__(self) -> None:
        if not self.next_cursor:
            self.next_cursor = None

    def __iter__(self) -> Iterator[T]:
        return iter(self.items)

    def __len__(self) -> int:
        return len(self.items)

    @overload
    def __getitem__(self, index: int) -> T: ...

    @overload
    def __getitem__(self, index: slice) -> list[T]: ...

    def __getitem__(self, index):
        return self.items[index]

    def __bool__(self) -> bool:
        return bool(self.items)

    @property
    def has_next(self) -> bool:
        """Whether another page can be fetched with ``next_cursor``."""
        return self.next_cursor is not None
