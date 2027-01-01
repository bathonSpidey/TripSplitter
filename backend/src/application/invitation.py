from src.domain.trip import Trip


def invitation(trip: Trip) -> str:
    return (
        f"We are going to {trip.destination}, {trip.start} to {trip.end}! "
        f"{len(trip.members)} friends, and we pay in {trip.base_currency}."
    )
