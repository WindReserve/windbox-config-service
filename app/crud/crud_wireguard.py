# from sqlalchemy.orm import Session

from typing import Type

from app.crud.base import CRUDBase, ModelType
from app.models.models_wireguard import (WireguardClientConfig,
                                         WireguardNatRule,
                                         WireguardServerConfig)
from app.schemas.schemas_wireguard import (WireguardClientConfigCreate,
                                           WireguardClientConfigUpdate,
                                           WireguardNatRuleCreate,
                                           WireguardNatRuleUpdate,
                                           WireguardServerConfigCreate,
                                           WireguardServerConfigUpdate)

# import models, schemas


class CRUDWireguardClientConfig(
        CRUDBase[
            WireguardClientConfig,
            WireguardClientConfigCreate,
            WireguardClientConfigUpdate
        ]):
    def __init__(self, model: Type[ModelType]):
        super().__init__(model)
        self.publish_message_on_update = True
        self.message_config_id = 'id'


wireguard_client_config = CRUDWireguardClientConfig(WireguardClientConfig)


class CRUDWireguardNatRule(
        CRUDBase[
            WireguardNatRule,
            WireguardNatRuleCreate,
            WireguardNatRuleUpdate
        ]):
    def __init__(self, model: Type[ModelType]):
        super().__init__(model)
        self.publish_message_on_update = True
        self.message_config_id = 'wg_client_config_id'


wireguard_nat_rule = CRUDWireguardNatRule(WireguardNatRule)


class CRUDWireguardServerConfig(
        CRUDBase[
            WireguardServerConfig,
            WireguardServerConfigCreate,
            WireguardServerConfigUpdate
        ]):
    # def __init__(self, model: Type[ModelType]):
    #     super().__init__(model)
    #     self.publish_message_on_update = True
    #     self.message_config_id = 'wg_client_config_id'
    pass


wireguard_server_config = CRUDWireguardServerConfig(WireguardServerConfig)
# def get_windbox(db: Session, windbox_id: int):
# return db.query(WireguardClientConfig).filter(WireguardClientConfig.id
# == windbox_id).first()

# def create_windbox(db: Session, windbox: WireguardClientConfigCreate):
#     db_windbox = WireguardClientConfig(id=windbox.id)
#     db.add(db_windbox)
#     db.commit()
#     db.refresh(db_windbox)
#     return db_windbox
