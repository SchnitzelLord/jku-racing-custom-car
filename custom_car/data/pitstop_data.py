import csv
from pathlib import Path
from custom_car.writer import Writer

class Pitstop:
    """
    A data class that stores some timing values for pitstops, if needed.
    """
    def __init__(self):
        """
        Creates a new Pitstop object with default values.
        """
        self.has_data = False
        self.tire_change_time_sec: float = 2
        self.battery_charge_time_sec: float = 0.02

def parse_pitstop_data(filename: Path) -> Pitstop:
    """
    Reads the data from the specified file and returns a Pitstop object.

    :param filename: The file to read from.
    :return: A data object containing the pistop data.
    """
    data = Pitstop()
    with open(filename) as csvfile:
        reader = csv.reader(csvfile)
        next(reader)
        for row in reader:
            data.has_data = True
            match row[0]:
                case 'tire_change_time_sec':
                    data.tire_change_time_sec = float(row[1])
                case 'battery_charge_time_sec':
                    data.battery_charge_time_sec = float(row[1])
                case _:
                    pass
    return data


def write_pitstop_data(data: Pitstop, output_path: Path):
    """
    Writes the pitstop data to a file in the specified output folder.

    :param data: The pitstop data to write.
    :param output_path: The path to the output folder.
    """
    if data.has_data:
        try:
            writer = Writer(output_path / 'car.ini')
            writer.load()
            writer.set_multiple_values('PIT_STOP', ['TYRE_CHANGE_TIME_SEC', 'FUEL_LITER_TIME_SEC'], [data.tire_change_time_sec, data.battery_charge_time_sec])
            writer.save()
        except FileNotFoundError:
            print("car.ini does not exist and could not be written to")
        except Exception as ex:
            print(ex)