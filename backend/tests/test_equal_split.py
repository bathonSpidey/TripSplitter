import pytest

from src.domain.equal_split import EqualSplit
from src.domain.money import Money

ANNA, ROB, BEN, BYTE = 1, 2, 3, 4


def cents(split: EqualSplit, total: int) -> list[int]:
    return [share.amount.cents for share in split.shares(1, Money(total, "CHF"))]


def test_ninety_francs_split_in_three() -> None:
    assert cents(EqualSplit([ANNA, ROB, BEN]), 9000) == [3000, 3000, 3000]


def test_ninety_francs_split_in_two() -> None:
    assert cents(EqualSplit([ANNA, ROB]), 9000) == [4500, 4500]


def test_the_leftover_cent_goes_to_the_first_friend() -> None:
    assert cents(EqualSplit([ANNA, ROB, BEN]), 10000) == [3334, 3333, 3333]


def test_the_shares_always_add_up_to_the_total() -> None:
    assert sum(cents(EqualSplit([ANNA, ROB, BEN]), 10001)) == 10001
    assert sum(cents(EqualSplit([ANNA, ROB, BEN, BYTE]), 10001)) == 10001


def test_a_bill_cannot_be_split_between_nobody() -> None:
    with pytest.raises(ValueError):
        EqualSplit([])
