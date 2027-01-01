from src.domain.trip_repository import TripRepository
from src.domain.user_repository import UserRepository


def add_member(trips: TripRepository, users: UserRepository, trip_id: int, user_id: int) -> None:
    friend = users.get(user_id)  # a stranger stops here
    trip = trips.get(trip_id)
    trip.add_member(friend.id)
    trips.save(trip)
