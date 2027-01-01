"""Not a test. Rob invites a robot dog he met at the station."""
from src.application.add_member import add_member
from src.database.connection import make_engine, make_sessions
from src.database.sqlite_trip_repository import SqliteTripRepository
from src.database.sqlite_user_repository import SqliteUserRepository

BYTE = 4  # four legs, number four
ZURICH = 2
sessions = make_sessions(make_engine())
trips = SqliteTripRepository(sessions)
users = SqliteUserRepository(sessions)

add_member(trips, users, ZURICH, BYTE)
print("Zurich", trips.get(ZURICH).members)
