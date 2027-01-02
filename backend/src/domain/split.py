"""The menu: one line. Give me the bill, and I tell you who owes what. It says what, never how."""
from typing import Protocol

from src.domain.expense_share import ExpenseShare
from src.domain.money import Money


class Split(Protocol):
    def shares(self, expense_id: int, total: Money) -> list[ExpenseShare]: ...
