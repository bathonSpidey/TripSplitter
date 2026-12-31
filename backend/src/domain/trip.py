from dataclasses import dataclass, field
from datetime import date, timedelta


@dataclass
class Trip:
    id: int
    destination: str
    base_currency: str
    start: date | None = None  # trips saved before today have no dates
    days: int | None = None
    _members: list = field(default_factory=list, init=False)
    _expenses: list = field(default_factory=list, init=False)
    _shares: list = field(default_factory=list, init=False)

    @property
    def end(self):
        if self.start is None:
            return None
        return self.start + timedelta(days=self.days - 1)

    def add_member(self, user_id):
        if user_id in self._members:
            raise ValueError("nobody can join twice")
        self._members.append(user_id)

    @property
    def members(self):
        return tuple(self._members)  # you can look, not push

    @property
    def expenses(self):
        return tuple(self._expenses)  # you can look, not push

    @property
    def shares(self):
        return tuple(self._shares)

    def add_expense(self, expense, shares):
        if expense.amount.currency != self.base_currency:
            raise ValueError(f"this trip only takes {self.base_currency}")
        if not expense.is_covered_by(shares):
            raise ValueError("shares do not add up")
        self._expenses.append(expense)
        self._shares.extend(shares)
