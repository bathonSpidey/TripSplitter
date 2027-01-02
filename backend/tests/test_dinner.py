"""One fondue for three, and the drinks: both old ways to split on one bill."""
from src.domain.equal_split import EqualSplit
from src.domain.expense_share import ExpenseShare
from src.domain.individual_split import IndividualSplit
from src.domain.money import Money

ANNA, ROB, BEN = 1, 2, 3
DRINKS = {ANNA: Money(1000, "CHF"), ROB: Money(1200, "CHF"), BEN: Money(800, "CHF")}


def dinner() -> list[ExpenseShare]:
    fondue = EqualSplit([ANNA, ROB, BEN]).shares(2, Money(9000, "CHF"))
    amounts = {share.user_id: share.amount + DRINKS[share.user_id] for share in fondue}
    return IndividualSplit(amounts).shares(2, Money(12000, "CHF"))


def test_everybody_pays_a_third_of_the_fondue_and_his_own_drinks() -> None:
    assert [share.amount.cents for share in dinner()] == [4000, 4200, 3800]


def test_the_dinner_adds_up_to_the_bill() -> None:
    assert sum(share.amount.cents for share in dinner()) == 12000
