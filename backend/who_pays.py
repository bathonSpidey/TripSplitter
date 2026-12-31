"""Not a test. Rob taps Join twice, then we split a dinner."""
from datetime import date
from unittest.mock import create_autospec

from src.application.add_member import add_member
from src.application.create_trip import create_trip
from src.domain.money import Money
from src.domain.splitter import ExpenseSplitter
from src.domain.trip_repository import TripRepository

ANNA, ROB, BEN = 1, 2, 3
trips = create_autospec(TripRepository, instance=True)

create_trip(trips, 2, "Zurich", "CHF", date(2027, 3, 2), 7, [ANNA])
zurich = trips.get.return_value = trips.save.call_args.args[0]
add_member(trips, 2, ROB)
add_member(trips, 2, BEN)
add_member(trips, 2, ROB)  # did it work? tap again

dinner = Money.parse("90", "CHF")
for share in ExpenseSplitter().split_equally(1, dinner, zurich.members):
    print("friend", share.user_id, "owes", share.amount)
