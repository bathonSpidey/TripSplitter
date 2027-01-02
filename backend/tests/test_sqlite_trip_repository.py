from collections.abc import Iterator
from datetime import date
from pathlib import Path

import pytest
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, sessionmaker

from src.database.connection import make_engine, make_sessions
from src.database.sqlite_trip_repository import SqliteTripRepository
from src.database.tables import Base, UserTable
from src.domain.expense import Expense
from src.domain.expense_share import ExpenseShare
from src.domain.money import Money
from src.domain.trip import Trip


@pytest.fixture
def sessions(tmp_path: Path) -> Iterator[sessionmaker[Session]]:
    engine = make_engine(f"sqlite:///{tmp_path / 'test.db'}")  # never trips.db
    Base.metadata.create_all(engine)
    sessions = make_sessions(engine)
    with sessions.begin() as session:
        for user_id, name in [(1, "Anna"), (2, "Rob"), (3, "Ben")]:
            session.add(UserTable(id=user_id, email=f"{name.lower()}@example.com", display_name=name, paypal_link=""))
    yield sessions
    engine.dispose()


ANNA, ROB, BEN = 1, 2, 3


def lobster_night() -> Trip:
    trip = Trip(1, "Prague", "EUR", date(2026, 6, 12), 4)
    for friend in [1, 2, 3]:
        trip.add_member(friend)
    dinner = Expense(1, 1, "Dinner", date(2026, 6, 14), 1, Money.parse("90", "EUR"))
    shares = [ExpenseShare(1, user, Money.parse(amount, "EUR")) for user, amount in [(1, "26"), (2, "60"), (3, "4")]]
    trip.add_expense(dinner, shares)
    return trip


def test_a_saved_trip_comes_back_the_same(sessions: sessionmaker[Session]) -> None:
    trips = SqliteTripRepository(sessions)

    trips.save(lobster_night())

    assert trips.get(1) == lobster_night()


def test_saving_twice_does_not_make_two_dinners(sessions: sessionmaker[Session]) -> None:
    trips = SqliteTripRepository(sessions)

    trips.save(lobster_night())
    trips.save(lobster_night())

    assert len(trips.get(1).expenses) == 1


def test_a_failed_save_leaves_nothing_behind(sessions: sessionmaker[Session]) -> None:
    trips = SqliteTripRepository(sessions)
    trip = lobster_night()
    trip.add_member(99)  # there is no user 99

    with pytest.raises(IntegrityError):
        trips.save(trip)

    with pytest.raises(LookupError):
        trips.get(1)


def test_the_friends_come_back(sessions: sessionmaker[Session]) -> None:
    trips = SqliteTripRepository(sessions)
    zurich = Trip(2, "Zurich", "CHF", date(2027, 3, 2), 7)
    for friend in [ANNA, ROB, BEN]:
        zurich.add_member(friend)

    trips.save(zurich)

    assert trips.get(2).members == (ANNA, ROB, BEN)
