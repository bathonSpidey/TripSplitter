"""Run once: this writes into the real trips.db, on purpose. It is not a test."""
from datetime import date

from src.application.add_expense import add_expense
from src.database.connection import make_engine, make_sessions
from src.database.sqlite_trip_repository import SqliteTripRepository
from src.domain.expense import Expense
from src.domain.money import Money
from src.domain.percentage_split import PercentageSplit

ANNA, ROB, BEN = 1, 2, 3
ZURICH = 2
trips = SqliteTripRepository(make_sessions(make_engine()))

hotel = Expense(3, ZURICH, "Hotel", date(2027, 3, 2), ANNA, Money.parse("600", "CHF"))
percents = {ANNA: 50, ROB: 30, BEN: 20}  # Anna has the room with the balcony
add_expense(trips, ZURICH, hotel, PercentageSplit(percents))
for share in trips.get(ZURICH).shares:
    if share.expense_id == hotel.id:
        print("friend", share.user_id, "owes", share.amount)
