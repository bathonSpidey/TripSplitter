from datetime import date
from unittest.mock import create_autospec

import pytest

from src.application.create_trip import create_trip
from src.domain.trip_repository import TripRepository

ANNA, ROB, BEN = 1, 2, 3
MARCH_2 = date(2027, 3, 2)


def test_creating_a_trip_saves_it():
    trips = create_autospec(TripRepository, instance=True)

    create_trip(trips, 2, "Zurich", "CHF", MARCH_2, 7, [ANNA, ROB])

    saved = trips.save.call_args.args[0]
    assert saved.destination == "Zurich"
    assert saved.base_currency == "CHF"
    assert list(saved.members) == [ANNA, ROB]
    assert saved.end == date(2027, 3, 8)


def test_nobody_is_on_the_list_twice():
    trips = create_autospec(TripRepository, instance=True)

    with pytest.raises(ValueError):
        create_trip(trips, 2, "Zurich", "CHF", MARCH_2, 7, [ANNA, ROB, ROB])
