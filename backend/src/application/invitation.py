def invitation(trip):
    return (
        f"We are going to {trip.destination}, {trip.start} to {trip.end}! "
        f"{len(trip.members)} friends, and we pay in {trip.base_currency}."
    )
