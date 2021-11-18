from sqlalchemy import Column, Integer, String
from sqlalchemy.sql.schema import ForeignKey

from app.db.database import Base


class WireguardClientConfig(Base):
    __tablename__ = "wireguard_client_configs"

    wireguard_client_config_id = Column(Integer, primary_key=True, index=True)
    ip_address = Column(String)  # try to enforce with regex
    allowed_ips = Column(String)
    windbox = Column(
        Integer,
        ForeignKey(
            "windboxes.windbox_id",
            name="fk__wireguard_client_config__windboxes"))
