from custom_car.data.wing_data import parse_wing_data, write_aero_wing_data, Wing
import csv
from pathlib import Path

from custom_car.occ.wing_pos_data import OccWingData


class AeroData:
    """
    A data class that stores all of the necessary aero data.
    """
    def __init__(self):
        """
        Creates a new AeroData object.
        """
        self.wings: list[Wing] = []


def parse_aero_data(filename: Path) -> AeroData:
    """
    Opens the specified file in the input directory and parses the data of each column as a separate wing.

    :param filename: The file to read from.
    :return: A data object containing a list of all the wings.
    """
    data = AeroData()
    with open(filename) as csvfile:
        reader = csv.reader(csvfile, delimiter=',')
        row = next(reader)
        num_columns = len(row)
        for i in range(num_columns):
            if i != 0:
                data.wings.append(parse_wing_data(filename, i))
    return data


def write_aero_data(data: AeroData, output_path: Path, wing_positions: OccWingData):  #also needs to write in setup.ini
    """
    Calls the write function for each wing in the specified data object.

    :param data: The aero data object containing all the wings.
    :param output_path: The path to the output folder
    """
    data.wings[0].position = wing_positions.front_wing
    data.wings[1].position = wing_positions.body_wing
    data.wings[2].position = wing_positions.rear_wing
    cur_controller_idx = 0
    for i in range(len(data.wings)):
        cur_controller_idx = write_aero_wing_data(data.wings[i], output_path, i, cur_controller_idx)
