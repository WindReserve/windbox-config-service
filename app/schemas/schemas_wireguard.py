# from typing import List, Optional
import ipaddress
from typing import List
from pydantic import BaseModel


class WireguardClientConfigBase(BaseModel):
    # Shared properties
    ip_address: ipaddress.IPv4Address
    allowed_ips: List[ipaddress.IPv4Network]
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
