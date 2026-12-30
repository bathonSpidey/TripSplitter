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
