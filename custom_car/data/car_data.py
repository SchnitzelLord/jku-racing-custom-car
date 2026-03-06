from aero_data import AeroData
from battery_data import BatteryData
from brakes_data import BrakeData
from drivetrain_data import DrivetrainData
from electronics_data import ElectronicsData
from engine_data import EngineData
from pitstop_data import Pitstop
from suspension_data import SuspensionData
from tyre_data import TyreData

class CarData:
    mass_kg: float
    dimensions: tuple
    inertia: float
    steer_lock_degrees: float
    steer_ratio: float
    aero_data: AeroData
    battery_data: BatteryData
    brake_data: BrakeData
    drivetrain_data: DrivetrainData
    electronics_data: ElectronicsData
    engine_data: EngineData
    pitstop_data: Pitstop
    suspension_data: SuspensionData
    tyres: list[TyreData]

def parse_general_data():
    pass

def parse_tyre_data():
    pass

def write_car_data():
    pass

