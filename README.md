# TripSplitter

Share trip costs with friends, fairly.
Split trip expenses between friends, fairly.

## Run it

You need [uv](https://docs.astral.sh/uv/). Run these in the `backend` folder:

```
uv run pytest
uv run alembic upgrade head
uv run python save_lobster.py
uv run python show_lobster.py
```

`save_lobster.py` is meant to run once, on a new database.

Episode 14 (single responsibility) adds creating a trip and adding friends. `who_pays.py`, `create_zurich.py` and `show_zurich.py` are demo scripts, not tests.
The database does not store friends or dates yet, so `show_zurich.py` prints "None to None! 0 friends". We fix that next.

The folders are now `src/domain` (objects and rules), `src/application` (what a user can do) and `src/database`. Episode 13 called them `models` and `logic`.

```
uv run python who_pays.py
uv run python create_zurich.py
uv run python show_zurich.py
```
