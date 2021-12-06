import enum

from app.db.database import Base

from sqlalchemy import Column, Integer, Enum


class MetricsTypes(enum.Enum):
    one = 'host_metrics'
    two = 'wg_metrics'
    three = 'prometheus_metrics'


class PrometheusTargetConfig(Base):
    __tablename__ = "prometheus_target_configs"

    id = Column(Integer, primary_key=True, index=True)
    metrics_type = Column(Enum(MetricsTypes))
