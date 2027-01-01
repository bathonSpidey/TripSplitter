"""Run once: this writes into the real trips.db, on purpose. It is not a test."""
from datetime import date

from src.database.connection import make_engine, make_sessions
from src.database.sqlite_trip_repository import SqliteTripRepository
from src.database.sqlite_user_repository import SqliteUserRepository
from src.application.add_expense import add_expense
from src.domain.expense import Expense
from src.domain.expense_share import ExpenseShare
from src.domain.money import Money
from src.domain.trip import Trip
from src.domain.user import User

sessions = make_sessions(make_engine())
trips = SqliteTripRepository(sessions)

users = SqliteUserRepository(sessions)
for user_id, name in [(1, "Anna"), (2, "Rob"), (3, "Ben")]:
    users.save(User(user_id, f"{name.lower()}@example.com", name, ""))

prague = Trip(1, "Prague", "EUR", date(2026, 6, 12), 4)
for friend in [1, 2, 3]:
    prague.add_member(friend)
trips.save(prague)

dinner = Expense(1, 1, "Dinner", date(2026, 6, 14), 1, Money.parse("90", "EUR"))
shares = [ExpenseShare(1, user, Money.parse(amount, "EUR")) for user, amount in [(2, "60"), (1, "26"), (3, "4")]]
add_expense(trips, 1, dinner, shares)
print("saved")
