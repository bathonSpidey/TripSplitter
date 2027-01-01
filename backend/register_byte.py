"""Run once: Byte gets an account. A new user depends on nothing."""
from src.database.connection import make_engine, make_sessions
from src.database.sqlite_user_repository import SqliteUserRepository
from src.domain.user import User

users = SqliteUserRepository(make_sessions(make_engine()))
users.save(User(4, "byte@example.com", "Byte", ""))
print("Welcome,", users.get(4).display_name)
