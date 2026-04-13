import csv
from pathlib import Path
from textwrap import dedent

from src.writer import Writer


class DrivetrainData:
    """
    A data class that stores all of the necessary drivetrain data.
    """
    def __init__(self):
        """
        Creates a new DrivetrainData object.
        """
        self.drive_type: str = ''
        self.gear_ratio: float = 9.0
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
    """
    Reads the drivetrain data from the specified file and returns a DrivetrainData object.

    :param filename: The file to read from.
    :return: A data object containing the drivetrain data.
    """
    data = DrivetrainData()
    with open(filename) as csvfile:
        reader = csv.reader(csvfile)
        next(reader)
        for row in reader:
            match row[0]:
                case 'type':
                    data.drive_type = row[1]
                case 'gear_ratio':
                    data.gear_ratio = float(row[1])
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


def write_drivetrain_data(data: DrivetrainData, output_path: Path):  # also needs to write in setup.ini
    """
    Writes the provided drivetrain data into a file in the specified output folder.

    :param data: The drivetrain data object.
    :param output_path: The path to the output folder.
    """
    try:
        writer = Writer(output_path / 'drivetrain.ini')
        writer.load()
        writer.set_value('TRACTION', 'TYPE', data.drive_type)
        writer.set_value('GEARS', 'FINAL', data.gear_ratio)
        if data.drive_type == 'AWD':
            input_str = dedent(f"""
            [AWD]
            FRONT_SHARE={data.front_share}
            FRONT_DIFF_POWER={data.front_diff_power}
            FRONT_DIFF_COAST={data.front_diff_coast}
            FRONT_DIFF_PRELOAD={data.front_diff_preload}
            CENTRE_DIFF_POWER={data.centre_diff_power}
            CENTRE_DIFF_COAST={data.centre_diff_coast}
            CENTRE_DIFF_PRELOAD={data.centre_diff_preload}
            REAR_DIFF_POWER={data.rear_diff_power}
            REAR_DIFF_COAST={data.rear_diff_coast}
            REAR_DIFF_PRELOAD={data.rear_diff_preload}
            
            """)
            writer.insert_after_section('DIFFERENTIAL', input_str)
        writer.save()
    except FileNotFoundError:
        print("drivetrain.ini does not exist and could not be written to")
    except Exception as ex:
        print(ex)
