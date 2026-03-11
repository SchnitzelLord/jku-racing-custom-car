import csv
from pathlib import Path
from custom_car.writer import Writer

class DrivetrainData:
    def __init__(self):
        self.drive_type: str = ''
        self.front_share: float = 0.0
        self.front_diff_power: float = 0.0
        self.front_diff_coast: float = 0.0
        self.front_diff_preload: float = 0.0
        self.centre_diff_power: float = 0.0
        self.centre_diff_coast: float = 0.0
        self.centre_diff_preload: float = 0.0
        self.rear_diff_power: float = 0.0
        self.rear_diff_coast: float = 0.0
        self.rear_diff_preload: float = 0.0


def parse_drivetrain_data(filename: Path) -> DrivetrainData:
    data = DrivetrainData()
    with open(filename) as csvfile:
        reader = csv.reader(csvfile)
        next(reader)
        for row in reader:
            match row[0]:
                case 'type':
                    data.drive_type = row[0]
                case 'front_share':
                    if data.drive_type == 'AWD':
                        data.front_share = float(row[1])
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

def write_drivetrain_data(data: DrivetrainData, output_path: Path): # also needs to write in setup.ini
    writer = Writer(output_path / 'drivetrain.ini')
    writer.load()
    writer.set_value('TRACTION', 'TYPE', data.drive_type)
    if data.drive_type == 'AWD':
        input_str = """
        [AWD]
        FRONT_SHARE={0}
        FRONT_DIFF_POWER={1}
        FRONT_DIFF_COAST={2}
        FRONT_DIFF_PRELOAD={3}
        CENTRE_DIFF_POWER={4}
        CENTRE_DIFF_COAST={5}
        CENTRE_DIFF_PRELOAD={5}
        REAR_DIFF_POWER={6}
        REAR_DIFF_COAST={7}
        REAR_DIFF_PRELOAD={8}
        """.format(data.front_share, data.front_diff_power, data.front_diff_coast, data.front_diff_preload, data.centre_diff_power, data.centre_diff_coast, data.centre_diff_preload, data.rear_diff_power, data.rear_diff_coast, data.rear_diff_preload)
        writer.insert_after_section('DIFFERENTIAL', input_str)
    writer.save()