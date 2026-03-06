import csv


class BrakeData:
    max_torque: float
    brake_toque_front_percentage: float
    handbrake_torque_rear_percentage: float

def parse_brake_data(filename: str) -> BrakeData:
    data = BrakeData()
    with open(filename) as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            match row[0]:
                case 'max_torque':
                    max_torque = float(row[1])
                case 'brake_torque_front':
                    brake_toque_front_percentage = float(row[1])
                case 'handbrake_torque_rear':
                    handbrake_torque_rear_percentage = float(row[1])
                case _:
                    pass

def write_brake_data():
    pass