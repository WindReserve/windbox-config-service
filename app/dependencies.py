from functools import lru_cache
from typing import Generator

from fastapi.param_functions import Depends
from sqlalchemy.orm.session import Session

from app.config import DevSettings, Settings
from app.db.session import get_db_session

from pika import BlockingConnection, ConnectionParameters

@lru_cache()
def get_settings() -> Settings:
    settings = Settings()
    if settings.environment == 'DEVELOPMENT':
        settings = DevSettings()
    return settings


def get_db(
    settings: Settings = Depends(get_settings)
) -> Generator[Session, None, None]:
    try:
        db: Session = get_db_session(settings.sqlalchemy_database_url)()
        db.begin()
        yield db
        db.commit()
    except BaseException:
        db.rollback()
    finally:
        db.close()


def get_message_broker(
    settings: Settings = Depends(get_settings)
):
    try:
        connection: BlockingConnection = BlockingConnection(
            ConnectionParameters(host=settings.rabbitmq_host)
        )
        channel = connection.channel()
        channel.exchange_declare(
            exchange='config-changes',
            exchange_type='fanout',
            durable=True
        )
        yield channel
    finally:
        connection.close()
