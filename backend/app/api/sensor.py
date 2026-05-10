from fastapi import APIRouter, HTTPException
from typing import List
from ..models.sensor import Measurement

router = APIRouter()

@router.get("/measurements", response_model=List[Measurement])
async def get_measurements(sensor_id: int | None = None):
    if sensor_id is None:
        return measurements
    return [m for m in measurements if m.sensor_id == sensor_id]
