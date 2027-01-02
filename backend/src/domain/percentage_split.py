from src.domain.expense_share import ExpenseShare
from src.domain.money import Money
from src.domain.split import Split


class PercentageSplit(Split):
    def __init__(self, percents: dict[int, int]) -> None:
        if sum(percents.values()) != 100:
            raise ValueError("the percentages must add up to 100")
        self._percents = percents

    def shares(self, expense_id: int, total: Money) -> list[ExpenseShare]:
        cents: dict[int, int] = {}
        lost: dict[int, int] = {}  # the piece of a cent that was cut off
        for friend, percent in self._percents.items():
            cents[friend], lost[friend] = divmod(total.cents * percent, 100)
        leftover = total.cents - sum(cents.values())
        for friend in sorted(lost, key=lambda friend: lost[friend], reverse=True)[:leftover]:
            cents[friend] += 1  # whoever lost the most gets the cent
        return [ExpenseShare(expense_id, friend, Money(amount, total.currency)) for friend, amount in cents.items()]
