"""Not a test. A new program reads the trip and shows the invitation."""
from src.application.invitation import invitation
from src.database.connection import make_engine, make_sessions
from src.database.sqlite_trip_repository import SqliteTripRepository

trips = SqliteTripRepository(make_sessions(make_engine()))

print(invitation(trips.get(2)))
