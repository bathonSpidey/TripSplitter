"""Run once: this writes into the real trips.db, on purpose. It is not a test."""
from datetime import date

from src.database.connection import make_engine, make_sessions
from src.database.sqlite_trip_repository import SqliteTripRepository
from src.database.tables import UserTable
from src.application.add_expense import add_expense
from src.domain.expense import Expense
from src.domain.expense_share import ExpenseShare
from src.domain.money import Money
from src.domain.trip import Trip

sessions = make_sessions(make_engine())
trips = SqliteTripRepository(sessions)

with sessions.begin() as session:  # users get their own repository later
    for user_id, name in [(1, "Anna"), (2, "Rob"), (3, "Ben")]:
        session.add(UserTable(id=user_id, email=f"{name.lower()}@example.com", display_name=name, paypal_link=""))

trips.save(Trip(1, "Prague", "EUR"))

dinner = Expense(1, 1, "Dinner", date(2026, 6, 14), 1, Money.parse("90", "EUR"))
shares = [ExpenseShare(1, user, Money.parse(amount, "EUR")) for user, amount in [(2, "60"), (1, "26"), (3, "4")]]
add_expense(trips, 1, dinner, shares)
print("saved")
