"""Keeps the promise of TripRepository with SQLite: domain objects become rows, and rows become domain objects."""
from datetime import date

from sqlalchemy import delete, select

from src.database.tables import ExpenseShareTable, ExpenseTable, TripTable
from src.domain.expense import Expense
from src.domain.expense_share import ExpenseShare
from src.domain.money import Money
from src.domain.trip import Trip


class SqliteTripRepository:
    def __init__(self, sessions):
        self._sessions = sessions

    def save(self, trip):
        with self._sessions.begin() as session:  # all or nothing
            session.merge(TripTable(id=trip.id, title=trip.destination, base_currency=trip.base_currency))
            _forget_expenses(session, trip.id)
            session.add_all(_expense_row(expense) for expense in trip.expenses)
            session.flush()  # the expenses must be there before their shares
            session.add_all(_share_row(share) for share in trip.shares)

    def get(self, trip_id):
        with self._sessions() as session:
            row = session.get(TripTable, trip_id)
            if row is None:
                raise LookupError(f"no trip {trip_id}")
            trip = Trip(row.id, row.title, row.base_currency)
            expenses = select(ExpenseTable).where(ExpenseTable.trip_id == trip_id).order_by(ExpenseTable.id)
            for expense_row in session.scalars(expenses):
                shares = select(ExpenseShareTable).where(ExpenseShareTable.expense_id == expense_row.id).order_by(ExpenseShareTable.user_id)
                expense = _expense(expense_row)
                # loaded data goes through the same door as new data
                trip.add_expense(expense, [_share(s, expense.amount.currency) for s in session.scalars(shares)])
            return trip


def _forget_expenses(session, trip_id):
    ours = select(ExpenseTable.id).where(ExpenseTable.trip_id == trip_id)
    session.execute(delete(ExpenseShareTable).where(ExpenseShareTable.expense_id.in_(ours)))
    session.execute(delete(ExpenseTable).where(ExpenseTable.trip_id == trip_id))


def _expense_row(expense):
    return ExpenseTable(
        id=expense.id, trip_id=expense.trip_id, title=expense.title, date=expense.date.isoformat(), paid_by=expense.paid_by,
        amount_cents=expense.amount.cents, currency=expense.amount.currency, source=expense.source, status=expense.status.value,
    )


def _expense(row):
    return Expense(
        row.id, row.trip_id, row.title, date.fromisoformat(row.date), row.paid_by,
        Money(row.amount_cents, row.currency), row.source, row.status,
    )


def _share_row(share):
    return ExpenseShareTable(expense_id=share.expense_id, user_id=share.user_id, amount_cents=share.amount.cents)


def _share(row, currency):
    return ExpenseShare(row.expense_id, row.user_id, Money(row.amount_cents, currency))
