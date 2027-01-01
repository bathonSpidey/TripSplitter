"""Run once: this writes into the real trips.db, on purpose. It is not a test."""
from datetime import date

from src.application.create_trip import create_trip
from src.application.invitation import invitation
from src.database.connection import make_engine, make_sessions
from src.database.sqlite_trip_repository import SqliteTripRepository
from src.database.sqlite_user_repository import SqliteUserRepository

ANNA, ROB, BEN = 1, 2, 3
sessions = make_sessions(make_engine())
trips, users = SqliteTripRepository(sessions), SqliteUserRepository(sessions)

zurich = create_trip(trips, users, 2, "Zurich", "CHF", date(2027, 3, 2), 7, [ANNA, ROB, BEN])
print(invitation(zurich))
