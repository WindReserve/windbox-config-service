#
# From tiangolo/full-stack-fastapi-postgresql
#
from typing import Any, Dict, Generic, List, Optional, Type, TypeVar, Union

from fastapi.encoders import jsonable_encoder
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.db.database import Base
from app.dependencies import publish_message

ModelType = TypeVar("ModelType", bound=Base)
CreateSchemaType = TypeVar("CreateSchemaType", bound=BaseModel)
UpdateSchemaType = TypeVar("UpdateSchemaType", bound=BaseModel)


class CRUDBase(Generic[ModelType, CreateSchemaType, UpdateSchemaType]):
    def __init__(self, model: Type[ModelType]):
        """
        CRUD object with default methods to Create, Read, Update, Delete (CRUD)

        **Parameters**

        * `model`: A SQLAlchemy model class
        * `schema`: A Pydantic model (schema) class
        """
        self.model = model
        self.publish_message_on_update = False
        self.message_config_id = None

    def get(self, db: Session, id: Any) -> Optional[ModelType]:
        return db.query(self.model).filter(self.model.id == id).first()

    # TODO: Change to use get_attr(self.id_field_name)
    # This requires adding of id_field_name to self.model: BaseModel

    #
    #  Potentially better implementation of get_multi:
    # https://github.com/acidjunk/fastapi-postgres-boilerplate/blob/558ac100977c7c6c9bb45d709c51f172aba2f988/server/crud/base.py#L39
    #
    def get_multi(
        self, db: Session, *, skip: int = 0, limit: int = 100
    ) -> List[ModelType]:
        return db.query(self.model).offset(skip).limit(limit).all()

    def get_filtered(
            self,
            db: Session,
            *,
            filters: dict = {},
            skip: int = 0,
            limit: int = 100) -> List[ModelType]:
        return db.query(
            self.model).filter_by(
            **filters).offset(skip).limit(limit).all()

    def create(
            self,
            db: Session,
            *,
            obj_in: CreateSchemaType,
            parent: dict = {},
            publish_message: Any = None) -> ModelType:
        obj_in_data = jsonable_encoder(obj_in)

        if(len(parent) > 0):
            parent_id_key = list(parent)[0]
            obj_in_data[parent_id_key] = parent[parent_id_key]

        db_obj = self.model(**obj_in_data)  # type: ignore
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)

        if self.publish_message_on_update:
            publish_message({
                'message': 'created',
                'config_id': getattr(db_obj, self.message_config_id)})

        return db_obj

    def update(
        self,
        db: Session,
        *,
        db_obj: ModelType,
        obj_in: Union[UpdateSchemaType, Dict[str, Any]],
        publish_message: Any = None
    ) -> ModelType:
        obj_data = jsonable_encoder(db_obj)
        if isinstance(obj_in, dict):
            update_data = obj_in
        else:
            update_data = obj_in.dict(exclude_unset=True)
        for field in obj_data:
            if field in update_data:
                setattr(db_obj, field, update_data[field])
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)

        if self.publish_message_on_update:
            publish_message({
                'message': 'updated',
                'config_id': getattr(db_obj, self.message_config_id)})

        return db_obj

    def remove(self, db: Session, *, id: int, publish_message: Any = None) -> ModelType:
        obj = db.query(self.model).get(id)
        db.delete(obj)
        db.commit()

        if self.publish_message_on_update:
            publish_message({
                'message': 'deleted',
                'config_id': getattr(obj, self.message_config_id)})

        return obj
