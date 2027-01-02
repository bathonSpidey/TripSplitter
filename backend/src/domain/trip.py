from dataclasses import dataclass, field
from datetime import date, timedelta

from src.domain.expense import Expense
from src.domain.expense_share import ExpenseShare


@dataclass
class Trip:
    id: int
    destination: str
    base_currency: str
    start: date
    days: int
    _members: list[int] = field(default_factory=list, init=False)
    _expenses: list[Expense] = field(default_factory=list, init=False)
    _shares: list[ExpenseShare] = field(default_factory=list, init=False)

    @property
    def end(self) -> date:
        return self.start + timedelta(days=self.days - 1)

    def add_member(self, user_id: int) -> None:
        if user_id in self._members:
            raise ValueError("nobody can join twice")
        self._members.append(user_id)

    @property
    def members(self) -> tuple[int, ...]:
        return tuple(self._members)  # you can look, not push

    @property
    def expenses(self) -> tuple[Expense, ...]:
        return tuple(self._expenses)  # you can look, not push

    @property
    def shares(self) -> tuple[ExpenseShare, ...]:
        return tuple(self._shares)

    def add_expense(self, expense: Expense, shares: list[ExpenseShare]) -> None:
        if expense.trip_id != self.id:
            raise ValueError("this bill belongs to another trip")
        for friend in [expense.paid_by, *(share.user_id for share in shares)]:
            if friend not in self._members:
                raise ValueError(f"{friend} is not on this trip")
        if expense.amount.currency != self.base_currency:
            raise ValueError(f"this trip only takes {self.base_currency}")
        if not expense.is_covered_by(shares):
            raise ValueError("shares do not add up")
        self._expenses.append(expense)
        self._shares.extend(shares)
