def add_expense(trips, trip_id, expense, shares):
    trip = trips.get(trip_id)
    trip.add_expense(expense, shares)  # the rules still guard the door
    trips.save(trip)
