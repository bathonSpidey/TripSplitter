from src.domain.expense import Expense
from src.domain.expense_share import ExpenseShare
from src.domain.trip_repository import TripRepository


def add_expense(trips: TripRepository, trip_id: int, expense: Expense, shares: list[ExpenseShare]) -> None:
    trip = trips.get(trip_id)
    trip.add_expense(expense, shares)  # the rules still guard the door
    trips.save(trip)
