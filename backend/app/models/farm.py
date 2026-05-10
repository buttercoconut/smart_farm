from pydantic import BaseModel
from datetime import datetime

class Farm(BaseModel):
    farm_id: int
    name: str
    location: str
    created_at: datetime | None = None
    updated_at: datetime | None = None

class Sensor(BaseModel):
    sensor_id: int
    farm_id: int
    sensor_type: str
    location: str
    created_at: datetime | None = None
    updated_at: datetime | None = None
