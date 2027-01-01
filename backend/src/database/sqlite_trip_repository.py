"""Keeps the promise of TripRepository with SQLite: domain objects become rows, and rows become domain objects."""
from datetime import date

from sqlalchemy import delete, select
from sqlalchemy.orm import Session, sessionmaker

from src.database.tables import ExpenseShareTable, ExpenseTable, TripMemberTable, TripTable
from src.domain.expense import Expense
from src.domain.expense_share import ExpenseShare
from src.domain.expense_status import ExpenseStatus
from src.domain.money import Money
from src.domain.trip import Trip
from src.domain.trip_repository import TripRepository


class SqliteTripRepository(TripRepository):
    def __init__(self, sessions: sessionmaker[Session]) -> None:
        self._sessions = sessions

    def save(self, trip: Trip) -> None:
        with self._sessions.begin() as session:  # all or nothing
            session.merge(_trip_row(trip))
            session.execute(delete(TripMemberTable).where(TripMemberTable.trip_id == trip.id))
            session.add_all(TripMemberTable(trip_id=trip.id, user_id=user_id) for user_id in trip.members)
            _forget_expenses(session, trip.id)
            session.add_all(_expense_row(expense) for expense in trip.expenses)
            session.flush()  # the expenses must be there before their shares
            session.add_all(_share_row(share) for share in trip.shares)

    def get(self, trip_id: int) -> Trip:
        with self._sessions() as session:
            row = session.get(TripTable, trip_id)
            if row is None:
                raise LookupError(f"no trip {trip_id}")
            trip = Trip(row.id, row.title, row.base_currency, date.fromisoformat(row.start), row.days)
            friends = select(TripMemberTable.user_id).where(TripMemberTable.trip_id == trip_id).order_by(TripMemberTable.user_id)
            for user_id in session.scalars(friends):
                trip.add_member(user_id)  # the same door as always
            expenses = select(ExpenseTable).where(ExpenseTable.trip_id == trip_id).order_by(ExpenseTable.id)
            for expense_row in session.scalars(expenses):
                shares = select(ExpenseShareTable).where(ExpenseShareTable.expense_id == expense_row.id).order_by(ExpenseShareTable.user_id)
                expense = _expense(expense_row)
                # loaded data goes through the same door as new data
                trip.add_expense(expense, [_share(s, expense.amount.currency) for s in session.scalars(shares)])
            return trip


def _trip_row(trip: Trip) -> TripTable:
    return TripTable(
        id=trip.id, title=trip.destination, base_currency=trip.base_currency,
        start=trip.start.isoformat(), days=trip.days,
    )


def _forget_expenses(session: Session, trip_id: int) -> None:
    ours = select(ExpenseTable.id).where(ExpenseTable.trip_id == trip_id)
    session.execute(delete(ExpenseShareTable).where(ExpenseShareTable.expense_id.in_(ours)))
    session.execute(delete(ExpenseTable).where(ExpenseTable.trip_id == trip_id))


def _expense_row(expense: Expense) -> ExpenseTable:
    return ExpenseTable(
        id=expense.id, trip_id=expense.trip_id, title=expense.title, date=expense.date.isoformat(), paid_by=expense.paid_by,
        amount_cents=expense.amount.cents, currency=expense.amount.currency, source=expense.source, status=expense.status.value,
    )


def _expense(row: ExpenseTable) -> Expense:
    return Expense(
        row.id, row.trip_id, row.title, date.fromisoformat(row.date), row.paid_by,
        Money(row.amount_cents, row.currency), row.source, ExpenseStatus(row.status),
    )


def _share_row(share: ExpenseShare) -> ExpenseShareTable:
    return ExpenseShareTable(expense_id=share.expense_id, user_id=share.user_id, amount_cents=share.amount.cents)


def _share(row: ExpenseShareTable, currency: str) -> ExpenseShare:
    return ExpenseShare(row.expense_id, row.user_id, Money(row.amount_cents, currency))
