from datetime import date
from unittest.mock import create_autospec

import pytest

from src.application.add_expense import add_expense
from src.domain.trip_repository import TripRepository
from src.domain.expense import Expense
from src.domain.individual_split import IndividualSplit
from src.domain.money import Money
from src.domain.trip import Trip


def prague() -> Trip:
    trip = Trip(1, "Prague", "EUR", date(2026, 6, 12), 4)
    for friend in [1, 2, 3]:
        trip.add_member(friend)
    return trip


DINNER = Expense(1, 1, "Dinner", date(2026, 6, 14), 1, Money.parse("90", "EUR"))
LOBSTER_NIGHT = IndividualSplit({2: Money.parse("60", "EUR"), 1: Money.parse("26", "EUR"), 3: Money.parse("4", "EUR")})


def test_adding_an_expense_saves_the_trip() -> None:
    trips = create_autospec(TripRepository, instance=True)
    trips.get.return_value = prague()

    add_expense(trips, 1, DINNER, LOBSTER_NIGHT)

    trips.get.assert_called_once_with(1)
    trips.save.assert_called_once()
    saved = trips.save.call_args.args[0]
    assert saved.expenses == (DINNER,)


def test_a_refused_expense_is_never_saved() -> None:
    trips = create_autospec(TripRepository, instance=True)
    trips.get.return_value = prague()

    with pytest.raises(ValueError):
        add_expense(trips, 1, DINNER, IndividualSplit({2: Money.parse("1", "EUR")}))

    trips.save.assert_not_called()
