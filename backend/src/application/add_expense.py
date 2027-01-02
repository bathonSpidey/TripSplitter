from src.domain.expense import Expense
from src.domain.split import Split
from src.domain.trip_repository import TripRepository


def add_expense(trips: TripRepository, trip_id: int, expense: Expense, split: Split) -> None:
    trip = trips.get(trip_id)
    trip.add_expense(expense, split.shares(expense.id, expense.amount))  # the rules still guard the door
    trips.save(trip)
