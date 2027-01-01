from datetime import date

from src.application.invitation import invitation
from src.domain.trip import Trip

ANNA, ROB = 1, 2


def test_the_invitation_says_where_when_and_who() -> None:
    zurich = Trip(2, "Zurich", "CHF", date(2027, 3, 2), 7)
    zurich.add_member(ANNA)
    zurich.add_member(ROB)

    assert invitation(zurich) == (
        "We are going to Zurich, 2027-03-02 to 2027-03-08! "
        "2 friends, and we pay in CHF."
    )
