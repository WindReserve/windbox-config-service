# from typing import List, Optional

from pydantic import BaseModel


class WireguardClientConfigBase(BaseModel):
    # Shared properties
    ip_address: str
    allowed_ips: str
    windbox: int


class WireguardClientConfigCreate(WireguardClientConfigBase):
    # Properties to receive on item creation
    pass


class WireguardClientConfigUpdate(WireguardClientConfigBase):
    # Properties to receive on item update
    pass


class WireguardClientConfig(WireguardClientConfigBase):
    # Properties shared by models stored in DB
    wireguard_client_config_id: int

    class Config:
        orm_mode = True
