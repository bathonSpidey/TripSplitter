from src.domain.money import Money
from src.domain.trip import Trip


class BalanceCalculator:
    def balances(self, trip: Trip) -> dict[int, Money]:
        nothing = Money(0, trip.base_currency)
        result: dict[int, Money] = {}
        counted = [e for e in trip.expenses if e.counts()]
        ids = [expense.id for expense in counted]
        for expense in counted:
            who = expense.paid_by
            result[who] = result.get(who, nothing) + expense.amount
        for share in trip.shares:
            if share.expense_id in ids:
                who = share.user_id
                result[who] = result.get(who, nothing) - share.amount
        return result
