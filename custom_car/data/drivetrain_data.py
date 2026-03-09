import csv

class DrivetrainData:
    def __init__(self):
        self.drive_type: str = ''
        self.front_diff_power: float = 0.0
        self.front_diff_coast: float = 0.0
        self.front_diff_preload: float = 0.0
        self.centre_diff_power: float = 0.0
        self.centre_diff_coast: float = 0.0
        self.centre_diff_preload: float = 0.0
        self.rear_diff_power: float = 0.0
        self.rear_diff_coast: float = 0.0
        self.rear_diff_preload: float = 0.0


def parse_drivetrain_data(filename: str) -> DrivetrainData:
    data = DrivetrainData()
    with open(filename) as csvfile:
        reader = csv.reader(csvfile)
        next(reader)
        for row in reader:
            match row[0]:
                case 'type':
                    data.drive_type = row[0]
                case 'front_diff_power':
                    if data.drive_type == 'AWD':
                        data.front_diff_power = float(row[1])
                case 'front_diff_coast':
                    if data.drive_type == 'AWD':
                        data.front_diff_coast = float(row[1])
                case 'front_diff_preload':
                    if data.drive_type == 'AWD':
                        data.front_diff_preload = float(row[1])
                case 'centre_diff_power':
                    if data.drive_type == 'AWD':
                        data.centre_diff_power = float(row[1])
                case 'centre_diff_coast':
                    if data.drive_type == 'AWD':
                        data.centre_diff_coast = float(row[1])
                case 'centre_diff_preload':
                    if data.drive_type == 'AWD':
                        data.centre_diff_preload = float(row[1])
                case 'rear_diff_power':
                    if data.drive_type == 'AWD':
                        data.rear_diff_power = float(row[1])
                case 'rear_diff_coast':
                    if data.drive_type == 'AWD':
                        data.rear_diff_coast = float(row[1])
                case 'rear_diff_preload':
                    if data.drive_type == 'AWD':
                        data.rear_diff_preload = float(row[1])
                case _:
                    pass
    return data

def write_drivetrain_data(data: DrivetrainData): # also needs to write in setup.ini
    pass