from datetime import date

from src.domain.trip import Trip
from src.domain.trip_repository import TripRepository
from src.domain.user_repository import UserRepository


def create_trip(
    trips: TripRepository,
    users: UserRepository,
    trip_id: int,
    destination: str,
    currency: str,
    start: date,
    days: int,
    members: list[int],
) -> Trip:
    trip = Trip(trip_id, destination, currency, start, days)
    for user_id in members:
        trip.add_member(users.get(user_id).id)
    trips.save(trip)
    return trip
