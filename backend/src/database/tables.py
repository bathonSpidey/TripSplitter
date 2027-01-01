"""The tables of our database. They live apart from src/domain (the domain), which knows nothing about the database."""
from sqlalchemy import CheckConstraint, ForeignKey, MetaData, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

from src.domain.expense_status import ExpenseStatus

NAMES = {
    "pk": "pk_%(table_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
}


class Base(DeclarativeBase):
    metadata = MetaData(naming_convention=NAMES)


# the allowed values come straight from the domain: ('added', 'disputed', 'settled')
STATUSES = tuple(status.value for status in ExpenseStatus)


class ExpenseTable(Base):
    __tablename__ = "expenses"
    __table_args__ = (
        CheckConstraint(f"status IN {STATUSES}", name="known_status"),
        {"sqlite_strict": True},
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    trip_id: Mapped[int] = mapped_column(ForeignKey("trips.id"))
    title: Mapped[str] = mapped_column(Text)
    date: Mapped[str] = mapped_column(Text)  # "2026-06-14"
    paid_by: Mapped[int] = mapped_column(ForeignKey("users.id"))
    amount_cents: Mapped[int]
    currency: Mapped[str] = mapped_column(Text)
    source: Mapped[str] = mapped_column(Text, default="manual")
    status: Mapped[str] = mapped_column(Text, default=ExpenseStatus.ADDED.value)


class UserTable(Base):
    __tablename__ = "users"
    __table_args__ = {"sqlite_strict": True}

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(Text, unique=True)
    display_name: Mapped[str] = mapped_column(Text)
    paypal_link: Mapped[str] = mapped_column(Text)


class TripTable(Base):
    __tablename__ = "trips"
    __table_args__ = {"sqlite_strict": True}

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(Text)
    base_currency: Mapped[str] = mapped_column(Text)
    start: Mapped[str] = mapped_column(Text)  # "2027-03-02"
    days: Mapped[int]


class TripMemberTable(Base):
    __tablename__ = "trip_members"
    __table_args__ = {"sqlite_strict": True}

    trip_id: Mapped[int] = mapped_column(ForeignKey("trips.id"), primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), primary_key=True)


class ExpenseShareTable(Base):
    __tablename__ = "expense_shares"
    __table_args__ = (
        CheckConstraint("amount_cents >= 0", name="not_negative"),
        {"sqlite_strict": True},
    )

    expense_id: Mapped[int] = mapped_column(ForeignKey("expenses.id"), primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), primary_key=True)
    amount_cents: Mapped[int]
