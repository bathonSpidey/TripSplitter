from src.domain.individual_split import IndividualSplit
from src.domain.money import Money


def test_everyone_can_pay_for_what_they_had() -> None:
    had = {1: "60", 2: "26", 3: "4"}
    split = IndividualSplit({who: Money.parse(text, "EUR") for who, text in had.items()})
    shares = split.shares(1, Money.parse("90", "EUR"))
    assert [share.amount.cents for share in shares] == [6000, 2600, 400]
