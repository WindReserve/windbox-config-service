from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import CheckConstraint, ForeignKey
from sqlalchemy.dialects.postgresql import INET
from sqlalchemy_utils import IPAddressType, ScalarListType, force_auto_coercion

from app.db.database import Base
from app.schemas.types import IPNetworkType

force_auto_coercion()


class WireguardClientConfig(Base):
    __tablename__ = "wg_client_configs"

    id = Column(Integer, primary_key=True, index=True)
    #ip_address = Column(IPAddressType)
    ip_address = Column(
        INET,
        CheckConstraint(
            r"ip_address ~ ^(10\.(25[0-5]\.|2[0-4]\d\.|[01]?\d{0,2}\.?){3})|(172\.(1[6-9]|2\d|3[01])\.(25[0-5]\.|2[0-4]\d\.|[01]?\d{0,2}\.?){2})|(192\.168\.(25[0-5]\.|2[0-4]\d\.|[01]?\d{0,2}\.?){2})$",
            name="ck__wireguard_client_config_ip_address"),
        nullable=False,
        default='10.0.0.0',
        )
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
    wg_server_config_id = Column(Integer, ForeignKey(
        "wg_server_configs.id",
        name="fk__wireguard_client_config__wireguard_server_configs"
    ))
    wg_server_config = relationship(
        'WireguardServerConfig', back_populates='wg_client_configs'
    )


class WireguardNatRule(Base):
    __tablename__ = "wg_nat_rules"

    id = Column(Integer, primary_key=True, index=True)
    source_address = Column(IPNetworkType)
    destination_address = Column(IPNetworkType)
    wg_client_config_id = Column(Integer, ForeignKey('wg_client_configs.id'))
    wg_client_config = relationship(
        'WireguardClientConfig',
        back_populates='nat_rules')
    # source
    # destination
    # wireguard_client = relation


class WireguardServerConfig(Base):
    __tablename__ = "wg_server_configs"

    id = Column(Integer, primary_key=True, index=True)
    organisation_id = Column(Integer)  # remote foreign key
    wireguard_ip = Column(IPAddressType)
    wireguard_endpoint = Column(String)
    wg_client_configs = relationship(
        'WireguardClientConfig', back_populates='wg_server_config'
    )
