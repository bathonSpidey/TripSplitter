# TripSplitter

Share trip costs with friends, fairly.
Split trip expenses between friends, fairly.

## Run it

You need [uv](https://docs.astral.sh/uv/). Run these in the `backend` folder, in this order, on a new database:

```
uv run pytest
uv run alembic upgrade head
uv run python save_lobster.py
uv run python create_zurich.py
uv run python register_byte.py
uv run python invite_byte.py
uv run python add_dinner.py
uv run python add_hotel.py
uv run python show_zurich.py
```

These are demo scripts, not tests. Run each of the "save", "create", "register", "invite" and "add" ones once.

If your database is from Episode 14, its friends were never stored: run `uv run alembic upgrade head`, then `uv run python invite_friends.py`.

## Episodes

- **13, mocks:** `save_lobster.py` and `show_lobster.py`.
- **14, single responsibility:** creating a trip and adding friends. `who_pays.py` now stops with "nobody can join twice", which is the fix working.
- **15, dependency inversion:** `UserRepository` and `TripRepository` are the menus, the `Sqlite...` classes are the cooks. Only a user with an account can join a trip. Friends and dates are now stored, and every trip must have dates (see the migration in `backend/migrations/versions`).

- **16, open/closed and the Strategy pattern:** `Split` is the menu; `EqualSplit`, `IndividualSplit` and `PercentageSplit` are the ways to split. A trip now refuses a bill from another trip or from somebody who is not on it.

The folders are `src/domain` (objects and rules), `src/application` (what a user can do) and `src/database`.
