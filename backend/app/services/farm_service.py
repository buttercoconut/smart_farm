from datetime import datetime
from .farm import Farm
from .sensor import Measurement, ControlAction

# In-memory storage for demo purposes
farms: dict[int, Farm] = {}
measurements: list[Measurement] = []
control_actions: list[ControlAction] = []

# Simple auto irrigation logic
def evaluate_irrigation(farm_id: int, soil_moisture: float, threshold: float = 30.0) -> bool:
    """Return True if irrigation should be triggered.
    """
    return soil_moisture < threshold

# Modbus stub (replace with real library in production)
class ModbusClient:
    def __init__(self, host: str, port: int = 502):
        self.host = host
        self.port = port

    def write_coil(self, address: int, value: bool) -> None:
        # Stub: just print
        print(f"Modbus write coil {address} -> {value} on {self.host}:{self.port}")

# Service functions

def trigger_irrigation(farm_id: int, sensor_id: int, soil_moisture: float) -> ControlAction:
    if evaluate_irrigation(farm_id, soil_moisture):
        client = ModbusClient(host="192.168.1.100")
        client.write_coil(address=1, value=True)  # Example coil
        action = ControlAction(
            control_action_id=len(control_actions)+1,
            farm_id=farm_id,
            action_type="irrigation_start",
            timestamp=datetime.utcnow(),
        )
        control_actions.append(action)
        return action
    else:
        raise ValueError("Soil moisture above threshold; no irrigation needed.")
