from datetime import date

from src.domain.balances import BalanceCalculator
from src.domain.equal_split import EqualSplit
from src.domain.expense import Expense
from src.domain.money import Money
from src.domain.trip import Trip


def trip_with_dinner() -> tuple[Trip, Expense]:
    trip = Trip(id=1, destination="Prague", base_currency="EUR", start=date(2026, 6, 12), days=4)
    for friend in [1, 2, 3]:
        trip.add_member(friend)
    dinner = Expense(
        id=1,
        trip_id=1,
        title="Dinner",
        date=date(2026, 6, 14),
        paid_by=1,
        amount=Money.parse("90", "EUR"),
    )
    shares = EqualSplit([1, 2, 3]).shares(1, dinner.amount)
    trip.add_expense(dinner, shares)
    return trip, dinner


def test_the_payer_is_owed_what_the_others_owe() -> None:
    trip, _ = trip_with_dinner()
    assert BalanceCalculator().balances(trip) == {
        1: Money(6000, "EUR"),
        2: Money(-3000, "EUR"),
        3: Money(-3000, "EUR"),
    }


def test_a_disputed_expense_leaves_no_balance() -> None:
    trip, dinner = trip_with_dinner()
    dinner.dispute()
    assert BalanceCalculator().balances(trip) == {}
