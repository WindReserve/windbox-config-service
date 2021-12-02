import json

from functools import lru_cache
import logging
from typing import Generator

from fastapi import Depends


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
    rabbitmq_host: str
):
    try:
        connection: BlockingConnection = BlockingConnection(
            ConnectionParameters(host=rabbitmq_host)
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
):
    logger = logging.getLogger('fastapi')
    settings = get_settings()
    channel = get_message_broker(settings.rabbitmq_host)

    properties = BasicProperties(
        content_type='application/json',
        type=f'config.{config_type}'
    )
    channel.__next__().basic_publish(
        exchange=settings.rabbitmq_exchange,
        routing_key=config_type,
        body=json.dumps(message),
        properties=properties
    )
    # TODO: refactor to integrate with fastapi logger
    logger.warning(
        "Published message to route %s for config id %s",
        config_type,
        message["config_id"])
