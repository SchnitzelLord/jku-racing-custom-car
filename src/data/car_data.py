from src.data.aero_data import AeroData, write_aero_data
from src.data.battery_data import BatteryData, write_battery_data
from src.data.brakes_data import BrakeData, write_brake_data
from src.data.drivetrain_data import DrivetrainData, write_drivetrain_data
from src.data.electronics_data import ElectronicsData, write_electronics_data
from src.data.engine_data import EngineData, write_engine_data
from src.data.pitstop_data import Pitstop, write_pitstop_data
from src.data.suspension_data import SuspensionData, write_suspension_data
from src.data.tyre_data import TyreData, write_tyre_data, parse_tyre_data
from src.occ.occ_data import OccSusData
from src.occ.wing_pos_data import OccWingData
from src.writer import Writer
import csv
from pathlib import Path


class CarData:
    """
    A data class that combines all of the necessary car data.
    """
    def __init__(self):
        """
        Creates a new CarData object.
        """
        self.mass_kg: float = 0.0
        self.dimensions: list[float] = []
        self.inertia: list[float] = []
        self.steer_lock_degrees: float = 0.0
        self.steer_ratio: float = 0.0
        self.pickup_front_height: float = 0.0
        self.pickup_rear_height: float = 0.0
        self.aero_data: AeroData = AeroData()
        self.battery_data: BatteryData = BatteryData()
        self.brake_data: BrakeData = BrakeData()
        self.drivetrain_data: DrivetrainData = DrivetrainData()
        self.electronics_data: ElectronicsData = ElectronicsData()
        self.engine_data: EngineData = EngineData()
        self.pitstop_data: Pitstop = Pitstop()
        self.suspension_data: SuspensionData = SuspensionData()
        self.tyres: list[TyreData] = []

    def parse_general_data(self, filename: Path):
        """
        Reads the car data from the specified file and save it in it's own car data.

        :param filename: The file to read from.
        """
        with open(filename) as csvfile:
            reader = csv.reader(csvfile)
            next(reader)
            for row in reader:
                match row[0]:
                    case 'mass':
                        self.mass_kg = float(row[1])
                    case 'length':
                        self.dimensions.insert(0, float(row[1]))
                    case 'width':
                        self.dimensions.insert(1, float(row[1]))
                    case 'height':
                        self.dimensions.insert(2, float(row[1]))
                    case 'steer_lock':
                        self.steer_lock_degrees = float(row[1])
                    case 'steer_ratio':
                        self.steer_ratio = float(row[1])
                    case 'pickup_front_height':
                        self.pickup_front_height = float(row[1])
                    case 'pickup_rear_height':
                        self.pickup_rear_height = float(row[1])
                    case _:
                        pass
        return self

    def parse_tyre_data(self, filename: Path):
        """
        Reads the tyre data from the specified file. Every two columns are one set of tyres. They are safed in an internal list.

        :param filename: The file to read from.
        """
        with open(filename) as csvfile:
            reader = csv.reader(csvfile, delimiter=',')
            row = next(reader)
            num_columns = len(row)
            for i in range(num_columns):
                if i != 0:
                    self.tyres.append(parse_tyre_data(filename, i))
                    self.tyres.append(parse_tyre_data(filename, i)) #same front and rear without having to rewrite everything

    def write_car_data(self, output_path: Path, front_sus_data: OccSusData, rear_sus_data: OccSusData, wing_positions: OccWingData):
        """
        Calls the necessary write function for each part of the car.

        :param output_path: The data output folder of the car.
        :param front_sus_data: The points of the front suspension gathered through selection in the GUI.
        :param rear_sus_data: The points of the rear suspension gathered through selection in the GUI.
        :param wing_positions: The points of the wing positions gathered through selection in the GUI.
        """
        data_path = output_path / "data"
        self.write_general_data(data_path, front_sus_data)
        write_aero_data(self.aero_data, data_path, wing_positions)
        #write_battery_data(self.battery_data, data_path)
        write_brake_data(self.brake_data, data_path)
        write_drivetrain_data(self.drivetrain_data, data_path)
        write_electronics_data(self.electronics_data, data_path)
        write_engine_data(self.engine_data, data_path)
        write_pitstop_data(self.pitstop_data, data_path)
        write_suspension_data(self.suspension_data, data_path, front_sus_data, rear_sus_data)
        for tyre in self.tyres:
            write_tyre_data(tyre, data_path, self.tyres.index(tyre))

    def write_general_data(self, output_path: Path, front_sus_data: OccSusData):
        """
        Writes the internally saved car data into a file in the specified output folder.

        :param output_path: The path to the output folder.
        :param front_sus_data: The points of the front suspension gathered through selection in the GUI. Used for the linear steer rod ratio.
        """
        try:
            writer = Writer(output_path / 'car.ini')
            writer.load()
            writer.set_multiple_values('BASIC', ['TOTALMASS', 'INERTIA'], [self.mass_kg, f"{self.dimensions[1]},{self.dimensions[2]},{self.dimensions[0]*0.8}"]) # since inertia calculations in AC are not very accurate, the length has to be smaller for a rear-engine car
            writer.set_multiple_values('CONTROLS', ['STEER_LOCK', 'STEER_RATIO', 'LINEAR_STEER_ROD_RATIO'],
                                       [self.steer_lock_degrees, self.steer_ratio, round(front_sus_data.linear_steer_ratio, 5)])
            writer.set_multiple_values('RIDE', ['PICKUP_FRONT_HEIGHT', 'PICKUP_REAR_HEIGHT'],
                                       [self.pickup_front_height, self.pickup_rear_height])
            writer.save()
        except FileNotFoundError:
            print("car.ini does not exist and could not be written to")
        except Exception:
            print("Could not write car.ini data")

    def write_collision_data(self, output_path: Path):
        """
        Creates a collider for the car and writes it's data into a file in the specified output folder.
        The collider is centered at 0,0,0 and has a size equivalent to the dimensions of the car.
        Deprecated, do not use.

        :param output_path: The path to the output folder.
        """
        try:
            writer = Writer(output_path / 'colliders.ini')
            writer.load()
            writer.set_multiple_values('COLLIDER_0', ['CENTRE', 'SIZE'],
                                       [', '.join(['0.0', '0.0', '0.0']), ', '.join(map(str, self.dimensions))])
            writer.save()
        except FileNotFoundError:
            print("colliders.ini does not exist and could not be written to")
        except Exception:
            print("Could not write colliders.ini data")
