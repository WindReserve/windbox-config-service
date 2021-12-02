import json

from functools import lru_cache
from typing import Generator

from fastapi.param_functions import Depends
from pika.adapters.blocking_connection import BlockingChannel
from sqlalchemy.orm.session import Session

from app.config import DevSettings, Settings
from app.db.session import get_db_session

from pika import BlockingConnection, ConnectionParameters, BasicProperties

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


def publish_message(
    message: dict,
    config_type: str = 'wireguard',
    channel: BlockingChannel = Depends(get_message_broker),
    settings: Settings = Depends(get_settings)
):

    properties = BasicProperties(
        content_type='application/json',
        type=f'config.{config_type}'
    )
    channel.basic_publish(
        exchange=settings.rabbitmq_exchange,
        routing_key=config_type,
        body=json.dumps(message),
        properties=properties
    )
    print(f"Published message to route {config_type}")
