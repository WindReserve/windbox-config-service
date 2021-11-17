from sqlalchemy import Column, Integer

from app.db.database import Base


class WireguardClientConfig(Base):
    __tablename__ = "wireguard_client_configs"

    wireguard_client_config_id = Column(Integer, primary_key=True, index=True)
