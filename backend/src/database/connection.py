"""How our app connects to the database."""
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "sqlite:///trips.db"


def make_engine(url=DATABASE_URL):
    engine = create_engine(url)

    @event.listens_for(engine, "connect")
    def check_the_links(connection, record):
        connection.execute("PRAGMA foreign_keys=ON")  # every new connection

    return engine


def make_sessions(engine):
    return sessionmaker(engine)
