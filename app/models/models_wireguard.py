import ipaddress

from sqlalchemy import Column, Integer, PickleType, String
from sqlalchemy.ext.mutable import MutableList
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy.sql.sqltypes import ARRAY, BLOB
from sqlalchemy_utils import IPAddressType, ScalarListType, force_auto_coercion

from app.db.database import Base

force_auto_coercion()


class WireguardClientConfig(Base):
    __tablename__ = "wg_client_configs"

    id = Column(Integer, primary_key=True, index=True)
    ip_address = Column(IPAddressType)
    allowed_ips = Column(ScalarListType())
    windbox_id = Column(
        Integer,
        ForeignKey(
            "windboxes.id",
            name="fk__wireguard_client_config__windboxes"))
    windbox = relationship('Windbox', back_populates='wireguard_configs')
    nat_rules = relationship(
        'WireguardNatRule',
        back_populates='wg_client_config')
    # server publickey? or rather retrieve directly from vpn server always?


class WireguardNatRule(Base):
    __tablename__ = "wg_nat_rules"

    id = Column(Integer, primary_key=True, index=True)
    source_address = Column(IPAddressType)
    destination_address = Column(IPAddressType)
    wg_client_config_id = Column(Integer, ForeignKey('wg_client_configs.id'))
    wg_client_config = relationship(
        'WireguardClientConfig',
        back_populates='nat_rules')
    # source
    # destination
    # wireguard_client = relation
