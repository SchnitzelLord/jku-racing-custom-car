import csv
from pathlib import Path
from custom_car.writer import Writer

class BrakeData:
    def __init__(self):
        self.max_torque: float = 0.0
        self.brake_toque_front_percentage: float = 0.0
        self.handbrake_torque_rear_percentage: float = 0.0

def parse_brake_data(filename: Path) -> BrakeData:
    data = BrakeData()
    with open(filename) as csvfile:
        reader = csv.reader(csvfile)
        next(reader)
        for row in reader:
            match row[0]:
                case 'max_torque':
                    data.max_torque = float(row[1])
                case 'brake_torque_front':
                    data.brake_toque_front_percentage = float(row[1])
                case 'handbrake_torque_rear':
                    data.handbrake_torque_rear_percentage = float(row[1])
                case _:
                    pass
    return data

def write_brake_data(data: BrakeData, output_path: Path):
    try:
        writer = Writer(output_path / 'brakes.ini')
        writer.load()
        writer.set_multiple_values('DATA', ['MAX_TORQUE', 'FRONT_SHARE', 'HANDBRAKE_TORQUE'], [data.max_torque, data.brake_toque_front_percentage, data.handbrake_torque_rear_percentage])
        writer.save()
    except FileNotFoundError:
        print("brakes.ini does not exist and could not be written to")
    except Exception as ex:
        print(ex)
