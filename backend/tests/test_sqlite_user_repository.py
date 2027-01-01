from collections.abc import Iterator
from pathlib import Path

import pytest

from src.database.connection import make_engine, make_sessions
from src.database.sqlite_user_repository import SqliteUserRepository
from src.database.tables import Base
from src.domain.user import User

BEN = User(3, "ben@example.com", "Ben", "")
BYTE = 4  # a good dog, but not a user


@pytest.fixture
def users(tmp_path: Path) -> Iterator[SqliteUserRepository]:
    engine = make_engine(f"sqlite:///{tmp_path / 'test.db'}")  # never trips.db
    Base.metadata.create_all(engine)
    yield SqliteUserRepository(make_sessions(engine))
    engine.dispose()


def test_a_saved_user_comes_back_the_same(users: SqliteUserRepository) -> None:
    users.save(BEN)

    assert users.get(3) == BEN


def test_there_is_no_byte_yet(users: SqliteUserRepository) -> None:
    with pytest.raises(LookupError, match="no user 4"):
        users.get(BYTE)
