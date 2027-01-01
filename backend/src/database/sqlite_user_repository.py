"""Keeps the promise of UserRepository with SQLite."""
from sqlalchemy.orm import Session, sessionmaker

from src.database.tables import UserTable
from src.domain.user import User
from src.domain.user_repository import UserRepository


class SqliteUserRepository(UserRepository):
    def __init__(self, sessions: sessionmaker[Session]) -> None:
        self._sessions = sessions

    def save(self, user: User) -> None:
        with self._sessions.begin() as session:
            session.merge(UserTable(id=user.id, email=user.email, display_name=user.display_name, paypal_link=user.paypal_link))

    def get(self, user_id: int) -> User:
        with self._sessions() as session:
            row = session.get(UserTable, user_id)
            if row is None:
                raise LookupError(f"no user {user_id}")
            return User(row.id, row.email, row.display_name, row.paypal_link)
