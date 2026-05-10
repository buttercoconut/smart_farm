from fastapi import APIRouter, HTTPException
from typing import List
from ..models.farm import Farm
from ..services.farm_service import trigger_irrigation

router = APIRouter()

@router.get("/", response_model=List[Farm])
async def list_farms():
    # Dummy data
    return list(farms.values())

@router.post("/irrigate", response_model=dict)
async def irrigate(farm_id: int, sensor_id: int, soil_moisture: float):
    try:
        action = trigger_irrigation(farm_id, sensor_id, soil_moisture)
        return {"status": "irrigation_started", "action_id": action.control_action_id}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
