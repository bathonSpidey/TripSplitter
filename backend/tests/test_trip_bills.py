"""The exercise of the last episode: only friends on the trip, and only bills of this trip."""
from datetime import date

import pytest

from src.domain.expense import Expense
from src.domain.expense_share import ExpenseShare
from src.domain.money import Money
from src.domain.trip import Trip

ANNA, ROB, BEN, BYTE, STRANGER = 1, 2, 3, 4, 99
PRAGUE, ZURICH = 1, 2


def zurich() -> Trip:
    trip = Trip(ZURICH, "Zurich", "CHF", date(2027, 3, 2), 7)
    for friend in [ANNA, ROB, BEN, BYTE]:
        trip.add_member(friend)
    return trip


def fondue(trip_id: int = ZURICH, paid_by: int = ROB) -> Expense:
    return Expense(2, trip_id, "Fondue", date(2027, 3, 3), paid_by, Money.parse("90", "CHF"))


def shares(*friends: int) -> list[ExpenseShare]:
    return [ExpenseShare(2, friend, Money.parse("30", "CHF")) for friend in friends]


def test_a_bill_goes_to_its_own_trip() -> None:
    with pytest.raises(ValueError):
        zurich().add_expense(fondue(trip_id=PRAGUE), shares(ANNA, ROB, BEN))


def test_somebody_who_is_not_on_the_trip_cannot_pay() -> None:
    with pytest.raises(ValueError):
        zurich().add_expense(fondue(paid_by=STRANGER), shares(ANNA, ROB, BEN))


def test_somebody_who_is_not_on_the_trip_cannot_share() -> None:
    with pytest.raises(ValueError):
        zurich().add_expense(fondue(), shares(ANNA, ROB, STRANGER))


def test_a_friend_on_the_trip_can_skip_a_bill() -> None:
    trip = zurich()
    trip.add_expense(fondue(), shares(ANNA, ROB, BEN))  # Byte does not eat
    assert BYTE in trip.members
    assert BYTE not in [share.user_id for share in trip.shares]
