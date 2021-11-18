from typing import List, Optional
from fastapi import APIRouter,Depends, HTTPException
from sqlalchemy.orm import Session

from app.crud import crud_wireguard
from app.dependencies import get_db
from app.schemas.schemas_wireguard import WireguardClientConfig
from app.utils.feature_flags import feature_flag


@feature_flag('api_endpoint_wireguard')
def get_wireguard_router() -> APIRouter():

    router = APIRouter(
        prefix="/wireguard-client",
        tags=["wireguard"],
        dependencies=[Depends(get_db)]
    )

    @router.get("/", response_model=List[WireguardClientConfig])
    async def read_wireguard_configs(*, db: Session = Depends(get_db)) -> List[WireguardClientConfig]:
        wireguard_client_configs = crud_wireguard.wireguard.get_multi(db)
        return wireguard_client_configs

    @router.get("/{id}", response_model=WireguardClientConfig)
    async def read_wireguard_config(*, db: Session = Depends(get_db), id: int) -> Optional[WireguardClientConfig]:
        wireguard_client_config = crud_wireguard.wireguard_client_config.get(db, id=id)
        if not wireguard_client_config:
            raise HTTPException(404)
        return wireguard_client_config

    return router
