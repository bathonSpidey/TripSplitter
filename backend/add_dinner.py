"""Run once: this writes into the real trips.db, on purpose. It is not a test."""
from datetime import date

from src.application.add_expense import add_expense
from src.database.connection import make_engine, make_sessions
from src.database.sqlite_trip_repository import SqliteTripRepository
from src.domain.equal_split import EqualSplit
from src.domain.expense import Expense
from src.domain.individual_split import IndividualSplit
from src.domain.money import Money

ANNA, ROB, BEN = 1, 2, 3
ZURICH = 2
trips = SqliteTripRepository(make_sessions(make_engine()))

dinner = Expense(2, ZURICH, "Dinner", date(2027, 3, 2), ROB, Money.parse("120", "CHF"))
drinks = {ANNA: Money.parse("10", "CHF"), ROB: Money.parse("12", "CHF"), BEN: Money.parse("8", "CHF")}

# the fondue is the same for everybody, the drinks are what you had. Byte does not eat.
fondue = EqualSplit([ANNA, ROB, BEN]).shares(dinner.id, Money.parse("90", "CHF"))
amounts = {share.user_id: share.amount + drinks[share.user_id] for share in fondue}
add_expense(trips, ZURICH, dinner, IndividualSplit(amounts))

for share in trips.get(ZURICH).shares:
    print("friend", share.user_id, "owes", share.amount)
