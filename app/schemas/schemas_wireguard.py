# from typing import List, Optional
import ipaddress
from typing import List
from pydantic import BaseModel





class WireguardAllowedIPsBase(BaseModel):
    # Share properties
    ip_range: ipaddress.IPv4Network
    wg_client_config_id: int


class WireguardAllowedIPsCreate(WireguardAllowedIPsBase):
    pass


class WireguardAllowedIPsUpdate(WireguardAllowedIPsBase):
    pass


class WireguardAllowedIPsNested(BaseModel):
    ip_range: ipaddress.IPv4Network = "192.168.178.0/24"


class WireguardAllowedIPs(WireguardAllowedIPsBase):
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

    class Config:
        orm_mode = True