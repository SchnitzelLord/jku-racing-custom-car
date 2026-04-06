import csv
from pathlib import Path
from custom_car.writer import Writer

# possible unnecessary if script is used
class BatteryData:
    """
    A data class that stores all of the necessary battery data.
    """
    def __init__(self):
        """
        Creates a new BatteryData object.
        """
        self.capacity: float = 0.0
        self.starting_charge: float = 0.0
        self.consumption: float = 0.0  # TODO: clear up what values are being used


def parse_battery_data(filename: Path) -> BatteryData:
    """
    Reads the battery data from the specified file and returns a BatteryData object.

    :param filename: The file to read from.
    :return: A data object containing the battery data.
    """
    data = BatteryData()
    with open(filename) as csvfile:
        reader = csv.reader(csvfile)
        next(reader)
        for row in reader:
            match row[0]:
                case 'capacity':
                    data.capacity = float(row[1])
                    data.starting_charge = data.capacity
                case 'consumption':
                    data.consumption = float(row[1])  # possibly calculate consumption based on values
                case _:
                    pass
    return data


def write_battery_data(data: BatteryData, output_path: Path):
    """
    Writes the provided battery data into a file in the the specified output folder.

    :param data: The battery data object.
    :param output_path: The path to the output folder.
    :return:
    """
    try:
        writer = Writer(output_path / 'car.ini')
        writer.load()
        writer.set_value('FUEL', 'CONSUMPTION', data.consumption)
        writer.save()
    except FileNotFoundError:
        print("car.ini does not exist and could not be written to")
    except Exception as ex:
        print(ex)
