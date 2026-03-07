import csv


class BrakeData:
    max_torque: float
    brake_toque_front_percentage: float
    handbrake_torque_rear_percentage: float

def parse_brake_data(filename: str) -> BrakeData:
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

def write_brake_data():
    pass