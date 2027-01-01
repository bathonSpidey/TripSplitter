"""The promise: what our rules and steps need from a place that keeps users."""
from typing import Protocol

from src.domain.user import User


class UserRepository(Protocol):
    def get(self, user_id: int) -> User: ...  # nobody there? then LookupError

    def save(self, user: User) -> None: ...
