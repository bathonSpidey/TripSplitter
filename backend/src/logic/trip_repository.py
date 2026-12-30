"""The promise: what our rules need from a place that keeps trips. It says what, never how."""
from typing import Protocol

from src.models.trip import Trip


class TripRepository(Protocol):
    def get(self, trip_id: int) -> Trip: ...

    def save(self, trip: Trip) -> None: ...
