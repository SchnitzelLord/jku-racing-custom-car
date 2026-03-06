
class EngineData:
    horsepower: float
    altitude_sensitivity: float
    inertia: float
    has_rev_limiter: bool
    rev_limiter: float
    rev_limiter_frequency: float
    idle_rpm: float
    coast_rpm: float
    braking_torque_Nm: float
    coast_linearity: int

def parse_engine_data(filename: str) -> EngineData:
    pass

def write_engine_data():
    pass