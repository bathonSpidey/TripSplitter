def add_member(trips, trip_id, user_id):
    trip = trips.get(trip_id)
    trip.add_member(user_id)
    trips.save(trip)
