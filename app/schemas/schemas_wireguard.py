# from typing import List, Optional
import ipaddress
from typing import List

from pydantic import BaseModel


class WireguardNatRuleBase(BaseModel):
    source_address: ipaddress.IPv4Network = "192.168.178.0/32"
    destination_address: ipaddress.IPv4Network = "192.168.178.0/24"
    wireguard_config_id: int


class WireguardNatRuleCreate(WireguardNatRuleBase):
    pass


class WireguardNatRuleUpdate(WireguardNatRuleBase):
    pass


class WireguardNatRule(WireguardNatRuleBase):
    id: int

    class Config:
        orm_mode = True


class WireguardClientConfigBase(BaseModel):
    # Shared properties
    ip_address: ipaddress.IPv4Address
    allowed_ips: List[ipaddress.IPv4Network] = ["192.168.178.0/24"]
    windbox_id: int = None


class WireguardClientConfigCreate(WireguardClientConfigBase):
    # Properties to receive on item creation
    pass


class WireguardClientConfigUpdate(WireguardClientConfigBase):
    # Properties to receive on item update
    pass


class WireguardClientConfig(WireguardClientConfigBase):
    # Properties shared by models stored in DB
    id: int
    nat_rules: List[WireguardNatRuleCreate]

    class Config:
        orm_mode = True
