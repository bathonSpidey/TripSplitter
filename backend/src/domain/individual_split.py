from src.domain.expense_share import ExpenseShare
from src.domain.money import Money
from src.domain.split import Split


class IndividualSplit(Split):
    def __init__(self, amounts: dict[int, Money]) -> None:
        self._amounts = amounts

    def shares(self, expense_id: int, total: Money) -> list[ExpenseShare]:
        # people typed these amounts, so the trip still checks the sum
        return [ExpenseShare(expense_id, friend, amount) for friend, amount in self._amounts.items()]
