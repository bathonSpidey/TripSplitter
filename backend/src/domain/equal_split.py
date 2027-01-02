from collections.abc import Sequence

from src.domain.expense_share import ExpenseShare
from src.domain.money import Money
from src.domain.split import Split


class EqualSplit(Split):
    def __init__(self, friends: Sequence[int]) -> None:
        if not friends:
            raise ValueError("nobody to split the bill between")
        self._friends = friends

    def shares(self, expense_id: int, total: Money) -> list[ExpenseShare]:
        each, leftover = divmod(total.cents, len(self._friends))
        return [
            ExpenseShare(expense_id, friend, Money(each + (1 if place < leftover else 0), total.currency))
            for place, friend in enumerate(self._friends)
        ]
