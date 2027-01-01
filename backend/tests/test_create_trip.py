from datetime import date
from unittest.mock import Mock, create_autospec

import pytest

from src.application.create_trip import create_trip
from src.domain.trip_repository import TripRepository
from src.domain.user import User
from src.domain.user_repository import UserRepository

ANNA, ROB, BEN, BYTE = 1, 2, 3, 4
MARCH_2 = date(2027, 3, 2)


@pytest.fixture
def trips() -> Mock:
    return create_autospec(TripRepository, instance=True)


@pytest.fixture
def users() -> Mock:
    users = create_autospec(UserRepository, instance=True)
    users.get.side_effect = lambda user_id: User(user_id, "", "", "")
    return users


def test_creating_a_trip_saves_it(trips: Mock, users: Mock) -> None:
    create_trip(trips, users, 2, "Zurich", "CHF", MARCH_2, 7, [ANNA, ROB])

    saved = trips.save.call_args.args[0]
    assert saved.destination == "Zurich"
    assert saved.base_currency == "CHF"
    assert list(saved.members) == [ANNA, ROB]
    assert saved.end == date(2027, 3, 8)


def test_nobody_is_on_the_list_twice(trips: Mock, users: Mock) -> None:
    with pytest.raises(ValueError):
        create_trip(trips, users, 2, "Zurich", "CHF", MARCH_2, 7, [ANNA, ROB, ROB])


def test_no_trip_with_somebody_we_do_not_know(trips: Mock, users: Mock) -> None:
    users.get.side_effect = [User(ANNA, "", "", ""), LookupError("no user 4")]

    with pytest.raises(LookupError):
        create_trip(trips, users, 2, "Zurich", "CHF", MARCH_2, 7, [ANNA, BYTE])

    trips.save.assert_not_called()
