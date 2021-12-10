import json
import logging
from functools import lru_cache
from typing import Generator

from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from pika import BasicProperties, BlockingConnection, ConnectionParameters
from pika.adapters.blocking_connection import BlockingChannel
from sqlalchemy.orm.session import Session

from app.config import DevSettings, Settings
from app.db.session import get_db_session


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


# def get_oauth2_scheme(settings: Settings = Depends(get_settings)):
#     oauth2_scheme = OAuth2PasswordBearer(tokenUrl=settings.oauth_token_url)
#     return oauth2_scheme()


oauth2_scheme = OAuth2PasswordBearer(tokenUrl='http://127.0.0.1:8001/user/login')

class OAuth2Scheme(OAuth2PasswordBearer):
    def __init__(self, tokenUrl: str, settings: Settings = Depends(get_settings), scheme_name: Optional[str] = None, scopes: Optional[Dict[str, str]] = None, description: Optional[str] = None, auto_error: bool = True):
        tokenUrl = settings.auth_url + "/login"
        super().__init__(tokenUrl, scheme_name=scheme_name, scopes=scopes, description=description, auto_error=auto_error)
    
    async def __call__(self, request: Request) -> Optional[str]:
        return await super().__call__(request)


