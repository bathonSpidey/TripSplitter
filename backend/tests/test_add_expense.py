from datetime import date
from unittest.mock import create_autospec

import pytest

from src.application.add_expense import add_expense
from src.domain.trip_repository import TripRepository
from src.domain.expense import Expense
from src.domain.expense_share import ExpenseShare
from src.domain.money import Money
from src.domain.trip import Trip

DINNER = Expense(1, 1, "Dinner", date(2026, 6, 14), 1, Money.parse("90", "EUR"))


def share(user_id: int, amount: str) -> ExpenseShare:
    return ExpenseShare(1, user_id, Money.parse(amount, "EUR"))


LOBSTER_NIGHT = [share(2, "60"), share(1, "26"), share(3, "4")]


def test_adding_an_expense_saves_the_trip() -> None:
    trips = create_autospec(TripRepository, instance=True)
    trips.get.return_value = Trip(1, "Prague", "EUR", date(2026, 6, 12), 4)

    add_expense(trips, 1, DINNER, LOBSTER_NIGHT)

    trips.get.assert_called_once_with(1)
    trips.save.assert_called_once()
    saved = trips.save.call_args.args[0]
    assert saved.expenses == (DINNER,)


def test_a_refused_expense_is_never_saved() -> None:
    trips = create_autospec(TripRepository, instance=True)
    trips.get.return_value = Trip(1, "Prague", "EUR", date(2026, 6, 12), 4)

    with pytest.raises(ValueError):
        add_expense(trips, 1, DINNER, [share(2, "1")])

    trips.save.assert_not_called()
