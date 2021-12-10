from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from app.db.database import Base


class Windbox(Base):
    __tablename__ = "windboxes"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
        autoincrement=True)
    hostname = Column(String)
    wireguard_configs = relationship(
        'WireguardClientConfig',
        back_populates='windbox', cascade='all, delete')
    # windpark
    # company
    # turbine
    #
