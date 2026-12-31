from src.database.connection import make_engine, make_sessions
from src.database.sqlite_trip_repository import SqliteTripRepository

trip = SqliteTripRepository(make_sessions(make_engine())).get(1)
rob = [share for share in trip.shares if share.user_id == 2]
print(trip.destination, "- Rob owes", rob[0].amount)
