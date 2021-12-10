from typing import Any

from pydantic import BaseSettings


class Settings(BaseSettings):
    app_name: str = "Windbox Config API"
    admin_email: str = "admin@example.com"
    items_per_user: int = 50
    sqlalchemy_database_url: str = \
        "postgresql://user:password@127.0.0.1:5432/db"
      
    rabbitmq_host: str = 'localhost'
    rabbitmq_exchange: str = 'config-changes'

    environment: str = "DEVELOPMENT"
    auth_url = "http://127.0.0.1:8001/user"

    # feature flags
    flag_api_endpoint_wireguard = True

    def __call__(self, *args: Any, **kwds: Any) -> Any:
        return super().__call__(*args, **kwds)


settings = Settings()


class DevSettings(Settings):
    # Development environment
    sqlalchemy_database_url = \
        "postgresql://postgres:testpassword@127.0.0.1:5432/config"

    def __call__(self, *args: Any, **kwds: Any) -> Any:
        return super().__call__(*args, **kwds)


class TestSettings(Settings):
    # Test DB
    sqlalchemy_database_url = \
        "postgresql://postgres:testpassword@127.0.0.1:5432/config-test"

    # Test feature flags
    flag_is_enabled: bool = True
    flag_is_disabled: bool = False

    def __call__(self, *args: Any, **kwds: Any) -> Any:
        return super().__call__(*args, **kwds)
