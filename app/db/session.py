from sqlalchemy import create_engine
from sqlalchemy.engine.base import Engine
from sqlalchemy.orm import sessionmaker


def get_db_session(database_uri: str) -> sessionmaker:

    connect_args = {}

    if 'sqlite' in database_uri:
        connect_args = {"check_same_thread": False}

    engine: Engine = create_engine(
        database_uri,
        pool_pre_ping=True,
        connect_args=connect_args
    )

    return sessionmaker(autocommit=False, autoflush=False, bind=engine)
