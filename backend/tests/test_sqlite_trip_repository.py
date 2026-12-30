from datetime import date

import pytest
from sqlalchemy.exc import IntegrityError

from src.database.connection import make_engine, make_sessions
from src.database.sqlite_trip_repository import SqliteTripRepository
from src.database.tables import Base, UserTable
from src.domain.expense import Expense
from src.domain.expense_share import ExpenseShare
from src.domain.money import Money
from src.domain.trip import Trip


@pytest.fixture
def sessions(tmp_path):
    engine = make_engine(f"sqlite:///{tmp_path / 'test.db'}")  # never trips.db
    Base.metadata.create_all(engine)
    sessions = make_sessions(engine)
    with sessions.begin() as session:
        for user_id, name in [(1, "Anna"), (2, "Rob"), (3, "Ben")]:
            session.add(UserTable(id=user_id, email=f"{name.lower()}@example.com", display_name=name, paypal_link=""))
    yield sessions
    engine.dispose()


def lobster_night(payer=1):
    trip = Trip(1, "Prague", "EUR")
    dinner = Expense(1, 1, "Dinner", date(2026, 6, 14), payer, Money.parse("90", "EUR"))
    shares = [ExpenseShare(1, user, Money.parse(amount, "EUR")) for user, amount in [(1, "26"), (2, "60"), (3, "4")]]
    trip.add_expense(dinner, shares)
    return trip


def test_a_saved_trip_comes_back_the_same(sessions):
    trips = SqliteTripRepository(sessions)

    trips.save(lobster_night())

    assert trips.get(1) == lobster_night()


def test_saving_twice_does_not_make_two_dinners(sessions):
    trips = SqliteTripRepository(sessions)

    trips.save(lobster_night())
    trips.save(lobster_night())

    assert len(trips.get(1).expenses) == 1


def test_a_failed_save_leaves_nothing_behind(sessions):
    trips = SqliteTripRepository(sessions)

    with pytest.raises(IntegrityError):
        trips.save(lobster_night(payer=99))  # there is no user 99

    with pytest.raises(LookupError):
        trips.get(1)
