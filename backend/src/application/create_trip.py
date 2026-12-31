from src.domain.trip import Trip


def create_trip(trips, trip_id, destination, currency, start, days, members):
    trip = Trip(trip_id, destination, currency, start, days)
    for user_id in members:
        trip.add_member(user_id)
    trips.save(trip)
    return trip
