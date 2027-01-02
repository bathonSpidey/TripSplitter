from datetime import date

import pytest

from src.domain.equal_split import EqualSplit
from src.domain.expense import Expense
from src.domain.expense_share import ExpenseShare
from src.domain.money import Money
from src.domain.trip import Trip


def prague() -> Trip:
    trip = Trip(id=1, destination="Prague", base_currency="EUR", start=date(2026, 6, 12), days=4)
    for friend in [1, 2, 3]:
        trip.add_member(friend)
    return trip


def dinner(currency: str = "EUR") -> Expense:
    return Expense(
        id=1,
        trip_id=1,
        title="Dinner",
        date=date(2026, 6, 14),
        paid_by=1,
        amount=Money.parse("90", currency),
    )


def test_trip_keeps_its_details() -> None:
    assert prague().destination == "Prague"
    assert prague().base_currency == "EUR"


def test_shares_must_add_up_to_the_amount() -> None:
    one_euro = ExpenseShare(1, 2, Money.parse("1", "EUR"))
    with pytest.raises(ValueError):
        prague().add_expense(dinner(), [one_euro])


def test_a_trip_only_takes_its_own_currency() -> None:
    francs = Money.parse("90", "CHF")
    shares = EqualSplit([1, 2, 3]).shares(1, francs)
    with pytest.raises(ValueError):
        prague().add_expense(dinner("CHF"), shares)


def test_there_is_no_window_into_a_trip() -> None:
    with pytest.raises(AttributeError):
        prague().expenses.append(dinner())


def test_a_negative_share_cannot_sneak_into_a_trip() -> None:
    with pytest.raises(ValueError):
        too_much = ExpenseShare(1, 2, Money.parse("100", "EUR"))
        minus_ten = ExpenseShare(1, 3, Money.parse("-10", "EUR"))
        prague().add_expense(dinner(), [too_much, minus_ten])


def test_a_trip_always_has_dates() -> None:
    with pytest.raises(TypeError):
        Trip(1, "Prague", "EUR")
