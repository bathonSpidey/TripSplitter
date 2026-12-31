"""Run once: this writes into the real trips.db, on purpose. It is not a test."""
from datetime import date

from src.application.create_trip import create_trip
from src.application.invitation import invitation
from src.database.connection import make_engine, make_sessions
from src.database.sqlite_trip_repository import SqliteTripRepository

ANNA, ROB, BEN = 1, 2, 3
trips = SqliteTripRepository(make_sessions(make_engine()))

zurich = create_trip(trips, 2, "Zurich", "CHF", date(2027, 3, 2), 7, [ANNA, ROB, BEN])
print(invitation(zurich))
