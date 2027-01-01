from src.domain.expense_share import ExpenseShare
from src.domain.money import Money


def test_a_share_says_who_owes_how_much() -> None:
    share = ExpenseShare(1, 2, Money.parse("30", "EUR"))
    assert share.user_id == 2
    assert share.amount == Money(3000, "EUR")


def test_a_share_of_nothing_is_fine() -> None:
    share = ExpenseShare(1, 2, Money(0, "EUR"))
    assert share.amount.cents == 0
