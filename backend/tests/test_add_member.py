from datetime import date
from unittest.mock import create_autospec

import pytest

from src.application.add_member import add_member
from src.domain.trip import Trip
from src.domain.trip_repository import TripRepository

ANNA, ROB, BEN = 1, 2, 3
MARCH_2 = date(2027, 3, 2)


def test_a_friend_can_join_later():
    trips = create_autospec(TripRepository, instance=True)
    trips.get.return_value = Trip(2, "Zurich", "CHF", MARCH_2, 7)

    add_member(trips, 2, BEN)

    saved = trips.save.call_args.args[0]
    assert list(saved.members) == [BEN]


def test_a_friend_cannot_join_twice():
    trips = create_autospec(TripRepository, instance=True)
    trips.get.return_value = Trip(2, "Zurich", "CHF", MARCH_2, 7)
    add_member(trips, 2, ROB)

    with pytest.raises(ValueError):
        add_member(trips, 2, ROB)
