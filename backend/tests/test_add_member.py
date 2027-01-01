from datetime import date
from unittest.mock import Mock, create_autospec

import pytest

from src.application.add_member import add_member
from src.domain.trip import Trip
from src.domain.trip_repository import TripRepository
from src.domain.user import User
from src.domain.user_repository import UserRepository

BEN = User(3, "ben@example.com", "Ben", "")
BYTE = 4  # a good dog, but not a user


@pytest.fixture
def trips() -> Mock:
    trips = create_autospec(TripRepository, instance=True)
    trips.get.return_value = Trip(2, "Zurich", "CHF", date(2027, 3, 2), 7)
    return trips


@pytest.fixture
def users() -> Mock:
    users = create_autospec(UserRepository, instance=True)
    users.get.return_value = BEN
    return users


def test_a_friend_can_join_later(trips: Mock, users: Mock) -> None:
    add_member(trips, users, 2, BEN.id)

    saved = trips.save.call_args.args[0]
    assert list(saved.members) == [BEN.id]


def test_a_friend_cannot_join_twice(trips: Mock, users: Mock) -> None:
    add_member(trips, users, 2, BEN.id)

    with pytest.raises(ValueError):
        add_member(trips, users, 2, BEN.id)


def test_a_dog_without_an_account_cannot_join(trips: Mock, users: Mock) -> None:
    users.get.side_effect = LookupError("no user 4")

    with pytest.raises(LookupError):
        add_member(trips, users, 2, BYTE)

    trips.save.assert_not_called()
