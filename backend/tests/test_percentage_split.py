import pytest

from src.domain.money import Money
from src.domain.percentage_split import PercentageSplit

ANNA, ROB, BEN = 1, 2, 3


def cents(percents: dict[int, int], total: int) -> list[int]:
    return [share.amount.cents for share in PercentageSplit(percents).shares(1, Money(total, "CHF"))]


def test_anna_pays_half_of_the_hotel() -> None:
    assert cents({ANNA: 50, ROB: 30, BEN: 20}, 60000) == [30000, 18000, 12000]


def test_percentages_must_add_up_to_100() -> None:
    with pytest.raises(ValueError):
        PercentageSplit({ANNA: 50, ROB: 30, BEN: 30})


def test_no_cent_gets_lost() -> None:
    assert cents({ANNA: 50, ROB: 30, BEN: 20}, 2495) == [1248, 748, 499]


def test_zero_percent_pays_nothing() -> None:
    assert cents({ANNA: 0, ROB: 50, BEN: 50}, 2495) == [0, 1248, 1247]
