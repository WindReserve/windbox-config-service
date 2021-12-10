import enum

from sqlalchemy import Column, Enum, Integer, String
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey

from app.db.database import Base


class MetricsTypes(enum.Enum):
    one = 'host_metrics'
    two = 'wg_metrics'
    three = 'prometheus_metrics'


class PrometheusTargetConfig(Base):
    __tablename__ = "prometheus_target_configs"

    id = Column(Integer, primary_key=True, index=True)
    metrics_type = Column(Enum(MetricsTypes), nullable=False)
    metrics_endpoint = Column(String)
    windbox_id = Column(
        Integer,
        ForeignKey(
            "windboxes.id",
            name="fk__prometheus_target_config__windboxes"))
    windbox = relationship('Windbox', back_populates='prometheus_configs')
