from sqlalchemy import Column, Integer, String, PickleType
from sqlalchemy.ext.mutable import MutableList
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy.orm import relationship
from app.db.database import Base


class WireguardClientConfig(Base):
    __tablename__ = "wireguard_client_configs"

    id = Column(Integer, primary_key=True, index=True)
    ip_address = Column(String)  # try to enforce with regex
    allowed_ips = Column(MutableList.as_mutable(PickleType))
    windbox_id = Column(
        Integer,
        ForeignKey(
            "windboxes.id",
            name="fk__wireguard_client_config__windboxes"))
    windbox = relationship('Windbox', back_populates='wireguard_configs')
    # server publickey? or rather retrieve directly from vpn server always?


# class WireguardNatRule(Base):
#     __tablename__ = "wireguard_nat_rule"

#     id = Column(Integer, primary_key=True, index=True)
#     # source
#     # destination
#     # wireguard_client = relation
