from pydantic import BaseModel
from datetime import datetime

class Measurement(BaseModel):
    measurement_id: int
    sensor_id: int
    crop_id: int | None = None
    timestamp: datetime
    value: float

class ControlAction(BaseModel):
    control_action_id: int
    farm_id: int
    action_type: str
    timestamp: datetime
