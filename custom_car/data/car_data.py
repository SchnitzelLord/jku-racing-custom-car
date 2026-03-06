from aero_data import AeroData
from battery_data import BatteryData
from brakes_data import BrakeData
from drivetrain_data import DrivetrainData
from electronics_data import ElectronicsData
from engine_data import EngineData
from pitstop_data import Pitstop
from suspension_data import SuspensionData
from tyre_data import TyreData
from tyre_data import parse_tyre_data
import csv

class CarData:
    mass_kg: float
    dimensions: list[float]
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

    def parse_general_data(self, filename: str):
        with open(filename) as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                match row[0]:
                    case 'mass':
                        self.mass_kg = float(row[1])
                    case 'length':
                        self.dimensions.insert(0,float(row[1]))
                    case 'width':
                        self.dimensions.insert(1,float(row[1]))
                    case 'height':
                        self.dimensions.insert(2,float(row[1]))
                    case 'steer_lock':
                        self.steer_lock_degrees = float(row[1])
                    case 'steer_ratio':
                        self.steer_ratio = float(row[1])
                    case _:
                        pass
        return self

    def parse_tyre_data(self, filename: str):
        tyre_idx = -1
        with open(filename) as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                match row[0]:
                    case 'name':
                        tyre_idx += 1
                        self.tyres.append(parse_tyre_data(reader, tyre_idx))
                    case _:
                        pass


    def write_car_data(self):
        pass

