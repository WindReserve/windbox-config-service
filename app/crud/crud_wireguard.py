# from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.models_wireguard import WireguardClientConfig
from app.schemas.schemas_wireguard import (WireguardClientConfigCreate,
                                           WireguardClientConfigUpdate)

# import models, schemas


class CRUDWireguardClientConfig(
        CRUDBase[WireguardClientConfig, WireguardClientConfigCreate, WireguardClientConfigUpdate]):
    pass


wireguard_client_config = CRUDWireguardClientConfig(WireguardClientConfig)


# def get_windbox(db: Session, windbox_id: int):
# return db.query(WireguardClientConfig).filter(WireguardClientConfig.id
# == windbox_id).first()

# def create_windbox(db: Session, windbox: WireguardClientConfigCreate):
#     db_windbox = WireguardClientConfig(id=windbox.id)
#     db.add(db_windbox)
#     db.commit()
#     db.refresh(db_windbox)
#     return db_windbox
