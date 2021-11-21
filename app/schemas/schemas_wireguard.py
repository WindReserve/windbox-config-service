# from typing import List, Optional
import ipaddress
from typing import List

from pydantic import BaseModel

from app.routers import wireguard


class WireguardNatRuleBase(BaseModel):
    source_address: ipaddress.IPv4Network = "192.168.178.1/32"
    destination_address: ipaddress.IPv4Network = "192.168.178.0/24"


class WireguardNatRuleCreate(WireguardNatRuleBase):
    pass


class WireguardNatRuleUpdate(WireguardNatRuleBase):
    pass


class WireguardNatRule(WireguardNatRuleBase):
    id: int
    wg_client_config_id: int

    class Config:
        orm_mode = True


class WireguardClientConfigBase(BaseModel):
    # Shared properties
    ip_address: ipaddress.IPv4Address
    allowed_ips: List[ipaddress.IPv4Network] = ["192.168.178.0/24"]
    windbox_id: int = None
    wg_server_config_id: int = None


class WireguardClientConfigCreate(WireguardClientConfigBase):
    # Properties to receive on item creation
    pass


class WireguardClientConfigUpdate(WireguardClientConfigBase):
    # Properties to receive on item update
    pass


class WireguardClientConfig(WireguardClientConfigBase):
    # Properties shared by models stored in DB
    id: int
    nat_rules: List[WireguardNatRule]

    class Config:
        orm_mode = True


class WireguardServerConfigBase(BaseModel):
    organisation_id: int
    wireguard_ip: ipaddress.IPv4Address
    wireguard_endpoint: str


class WireguardServerConfigCreate(WireguardServerConfigBase):
    pass


class WireguardServerConfigUpdate(WireguardServerConfigBase):
    pass


class WireguardServerConfig(WireguardServerConfigBase):
    id: int
    wg_client_configs: List[WireguardClientConfig]

    class Config:
        orm_mode = True