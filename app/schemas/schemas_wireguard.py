# from typing import List, Optional
import ipaddress
from typing import List
from urllib.parse import urlparse

from pydantic import BaseModel, ValidationError, validator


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


class WireguardServerConfigBase(BaseModel):
    organisation_id: int
    wireguard_ip: ipaddress.IPv4Address
    wireguard_endpoint: str = "vpn.example.com:51820"

    @validator("wireguard_endpoint")
    def endpoint_must_be_url(cls, v):
        url = urlparse(f"//{v}")
        if url.hostname is not None and \
            url.port is not None and \
                url.scheme == '':
            return url.geturl()[2:]
        else:
            raise ValidationError(
                "Endpoint must be of format vpn.example.com:51820"
            )


class WireguardServerConfigCreate(WireguardServerConfigBase):
    pass


class WireguardServerConfigUpdate(WireguardServerConfigBase):
    pass


class WireguardServerConfig(WireguardServerConfigBase):
    id: int

    class Config:
        orm_mode = True


class WindparkSubnetClientBase(BaseModel):
    name: str


class WindparkSubnetClient(WindparkSubnetClientBase):
    id: int

    class Config:
        orm_mode = True


class WireguardClientSubnetBase(BaseModel):
    wg_client_config_id: int
    subnet_clients: List[WindparkSubnetClient]


class WireguardClientSubnet(WireguardClientSubnetBase):
    id: int


class WireguardClientConfigBase(BaseModel):
    # Shared properties
    ip_address: ipaddress.IPv4Address
    allowed_ips: List[WireguardClientSubnet] = ["192.168.178.0/24"]
    wg_server_config_id: int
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
    nat_rules: List[WireguardNatRule]
    wg_server_config: WireguardServerConfig = None

    class Config:
        orm_mode = True
