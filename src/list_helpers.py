"""Collection and sequence helpers."""

from typing import Iterable, List, TypeVar

T = TypeVar("T")


def chunk_list(items: List[T], size: int) -> List[List[T]]:
    """Split items into chunks of at most `size` elements."""
    if size <= 0:
        raise ValueError("size must be positive")
    return [items[i : i + size] for i in range(0, len(items), size)]


def unique_ordered(items: Iterable[T]) -> List[T]:
    """Return unique items while preserving their first-seen order."""
    seen = set()
    result: List[T] = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result
