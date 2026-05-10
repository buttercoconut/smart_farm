from fastapi import FastAPI
from .api import farm, sensor

app = FastAPI(title="Smart Farm Backend")

app.include_router(farm.router, prefix="/farm", tags=["farm"])
app.include_router(sensor.router, prefix="/sensor", tags=["sensor"])

# Health check
@app.get("/health")
async def health_check():
    return {"status": "ok"}
