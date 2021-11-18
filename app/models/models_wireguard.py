from sqlalchemy import Column, Integer, String
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy.orm import relationship
from app.db.database import Base


class WireguardClientConfig(Base):
    __tablename__ = "wireguard_client_configs"

    wireguard_client_config_id = Column(Integer, primary_key=True, index=True)
    ip_address = Column(String)  # try to enforce with regex
    allowed_ips = Column(String)
    windbox_id = Column(
        Integer,
        ForeignKey(
            "windboxes.id",
            name="fk__wireguard_client_config__windboxes"))
    windbox = relationship('Windbox', back_populates='wireguard_configs')
