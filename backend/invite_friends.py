"""Run once: the database never stored our friends, so we add them now. It is not a test."""
from src.application.add_member import add_member
from src.database.connection import make_engine, make_sessions
from src.database.sqlite_trip_repository import SqliteTripRepository
from src.database.sqlite_user_repository import SqliteUserRepository

ANNA, ROB, BEN = 1, 2, 3
PRAGUE, ZURICH = 1, 2
sessions = make_sessions(make_engine())
trips = SqliteTripRepository(sessions)
users = SqliteUserRepository(sessions)

for trip_id in [PRAGUE, ZURICH]:
    for friend in [ANNA, ROB, BEN]:
        add_member(trips, users, trip_id, friend)
    print(trips.get(trip_id).destination, trips.get(trip_id).members)
