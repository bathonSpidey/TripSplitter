"""How our app connects to the database."""
from sqlite3 import Connection

from sqlalchemy import Engine, create_engine, event
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import ConnectionPoolEntry

DATABASE_URL = "sqlite:///trips.db"


def make_engine(url: str = DATABASE_URL) -> Engine:
    engine = create_engine(url)

    @event.listens_for(engine, "connect")
    def check_the_links(connection: Connection, record: ConnectionPoolEntry) -> None:
        connection.execute("PRAGMA foreign_keys=ON")  # every new connection

    return engine


def make_sessions(engine: Engine) -> sessionmaker[Session]:
    return sessionmaker(engine)
