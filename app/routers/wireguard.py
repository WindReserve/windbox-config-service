from http import HTTPStatus
from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.crud import crud_wireguard
from app.dependencies import get_db, publish_message
from app.schemas.schemas_wireguard import (WireguardClientConfig,
                                           WireguardClientConfigCreate,
                                           WireguardClientConfigUpdate,
                                           WireguardNatRule,
                                           WireguardNatRuleCreate,
                                           WireguardNatRuleUpdate,
                                           WireguardServerConfig,
                                           WireguardServerConfigCreate,
                                           WireguardServerConfigUpdate)
from app.utils.feature_flags import feature_flag


@feature_flag('api_endpoint_wireguard')
def get_wireguard_client_router() -> APIRouter():

    router = APIRouter(
        prefix="/wireguard-client",
        tags=["wireguard"],
        dependencies=[Depends(get_db)]
    )

    @router.post("/", response_model=WireguardClientConfig)
    async def create_wireguard_config(
        *,
        wireguard_config: WireguardClientConfigCreate,
        db: Session = Depends(get_db)
    ) -> WireguardClientConfig:
        db_obj = crud_wireguard.wireguard_client_config.create(
            db, obj_in=wireguard_config)
        publish_message({"hostname": '192.168.158.143', 'config_id': db_obj.id})
        return db_obj

    @router.get("/", response_model=List[WireguardClientConfig])
    async def read_wireguard_configs(
        *, db: Session = Depends(get_db)
    ) -> List[WireguardClientConfig]:
        wireguard_client_configs = crud_wireguard \
            .wireguard_client_config.get_multi(db)
        return wireguard_client_configs

    @router.get("/{id}", response_model=WireguardClientConfig)
    async def read_wireguard_config(
        *, db: Session = Depends(get_db), id: int
    ) -> Optional[WireguardClientConfig]:
        wireguard_client_config = crud_wireguard.wireguard_client_config.get(
            db, id=id)
        if not wireguard_client_config:
            raise HTTPException(404)
        return wireguard_client_config

    @router.put("/{id}", response_model=WireguardClientConfig)
    async def update_wireguard_client_config(
        *,
        id: int,
        wireguard_client_config: WireguardClientConfigUpdate,
        db: Session = Depends(get_db)
    ) -> WireguardClientConfig:
        current_wireguard_config = crud_wireguard.wireguard_client_config.get(
            db, id)
        if not current_wireguard_config:
            raise HTTPException(404)
        return crud_wireguard.wireguard_client_config.update(
            db,
            db_obj=current_wireguard_config,
            obj_in=wireguard_client_config
        )

    @router.delete("/{id}", response_model=None,
                   status_code=HTTPStatus.NO_CONTENT)
    async def delete_wireguard_client_config(
        id: int, db: Session = Depends(get_db)
    ):
        wg_config = crud_wireguard.wireguard_client_config.get(db, id=id)
        if not wg_config:
            raise HTTPException(404)
        return crud_wireguard.wireguard_client_config.remove(db=db, id=id)

    # NAT rules

    @router.post("/{wg_config_id}/nat-rules/", response_model=WireguardNatRule)
    async def create_wireguard_client_config_nat_rule(
        wg_config_id: int,
        nat_rule: WireguardNatRuleCreate,
        db: Session = Depends(get_db)
    ) -> Optional[WireguardNatRule]:
        return crud_wireguard.wireguard_nat_rule.create(
            db, obj_in=nat_rule, parent={
                "wg_client_config_id": wg_config_id})

    @router.get("/{wg_config_id}/nat-rules/",
                response_model=List[WireguardNatRule])
    async def read_wireguard_client_config_nat_rules(
        wg_config_id: int, db: Session = Depends(get_db)
    ) -> Optional[List[WireguardNatRule]]:
        nat_rules = crud_wireguard.wireguard_nat_rule.get_filtered(
            db, filters={"wg_client_config_id": wg_config_id})
        return nat_rules

    @router.get("/{wg_config_id}/nat-rules/{id}",
                response_model=WireguardNatRule)
    async def read_wireguard_client_config_nat_rule(
        wg_config_id: int, id: int, db: Session = Depends(get_db)
    ) -> Optional[WireguardNatRule]:
        nat_rule = crud_wireguard.wireguard_nat_rule.get(db, id=id)
        if not nat_rule:
            raise HTTPException(404)
        return nat_rule

    @router.put("/{wg_config_id}/nat-rules/{id}",
                response_model=WireguardNatRule)
    async def update_wireguard_client_config_nat_rule(
        wg_config_id: int,
        id: int, nat_rule: WireguardNatRuleUpdate,
        db: Session = Depends(get_db)
    ) -> Optional[WireguardNatRule]:
        current_nat_rule = crud_wireguard.wireguard_nat_rule.get(db, id=id)
        if not current_nat_rule:
            raise HTTPException(404)
        return crud_wireguard.wireguard_nat_rule.update(
            db, db_obj=current_nat_rule, obj_in=nat_rule)

    @router.delete("/{wg_config_id}/nat-rules/{id}",
                   response_model=None, status_code=HTTPStatus.NO_CONTENT)
    async def delete_wireguard_client_config_nat_rule(
        id: int, db: Session = Depends(get_db)
    ):
        nat_rule = crud_wireguard.wireguard_nat_rule.get(db, id=id)
        if not nat_rule:
            raise HTTPException(404)
        return crud_wireguard.wireguard_nat_rule.remove(db, id=id)

    return router


@feature_flag('api_endpoint_wireguard')
def get_wireguard_server_router() -> APIRouter():
    router = APIRouter(
        prefix="/wireguard-server",
        tags=["wireguard"],
        dependencies=[Depends(get_db)]
    )

    @router.post("/", response_model=WireguardServerConfig)
    async def create_wireguard_server_config(
        *,
        wg_server_config: WireguardServerConfigCreate,
        db: Session = Depends(get_db)
    ) -> WireguardServerConfig:
        return crud_wireguard.wireguard_server_config.create(
            db, obj_in=wg_server_config)

    @router.get("/", response_model=List[WireguardServerConfig])
    async def read_wireguard_server_configs(
        *,
        db: Session = Depends(get_db)
    ) -> List[WireguardServerConfig]:
        return crud_wireguard.wireguard_server_config.get_multi(db)

    @router.get("/{id}", response_model=WireguardServerConfig)
    async def read_wireguard_server_config(
        *, db: Session = Depends(get_db), id: int
    ) -> Optional[WireguardClientConfig]:
        wireguard_config = crud_wireguard.wireguard_server_config.get(
            db, id=id)
        if not wireguard_config:
            raise HTTPException(404)
        return wireguard_config

    @router.put("/{id}", response_model=WireguardServerConfig)
    async def update_wireguard_server_config(
        *,
        id: int,
        wireguard_server_config: WireguardServerConfigUpdate,
        db: Session = Depends(get_db)
    ) -> Optional[WireguardServerConfig]:
        current_wireguard_config = crud_wireguard.wireguard_server_config.get(
            db, id=id)
        if not current_wireguard_config:
            raise HTTPException(404)
        return crud_wireguard.wireguard_server_config.update(
            db,
            db_obj=current_wireguard_config,
            obj_in=wireguard_server_config
        )

    @router.delete("/{id}", response_model=None,
                   status_code=HTTPStatus.NO_CONTENT)
    async def delete_wireguard_server_config(
            id: int, db: Session = Depends(get_db)):
        wg_config = crud_wireguard.wireguard_server_config.get(db, id=id)
        if not wg_config:
            raise HTTPException(404)
        return crud_wireguard.wireguard_server_config.remove(db, id=id)

    return router
