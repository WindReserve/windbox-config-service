# from typing import List, Optional

from pydantic import BaseModel


class WireguardBase(BaseModel):
    # Shared properties
    ip_address: str
    allowed_ips: str
    windbox: int


class WireguardCreate(WireguardBase):
    # Properties to receive on item creation
    pass


class WireguardUpdate(WireguardBase):
    # Properties to receive on item update
    pass


class Wireguard(WireguardBase):
    # Properties shared by models stored in DB
    wireguard_client_config_id: int

    class Config:
        orm_mode = True
