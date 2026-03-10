from custom_car.data.wing_data import parse_wing_data, write_aero_wing_data, Wing
from custom_car.writer import Writer
import csv

class AeroData:
    def __init__(self):
        self.wings: list[Wing] = []

def parse_aero_data(filename: str) -> AeroData:
    data = AeroData()
    with open(filename) as csvfile:
        reader = csv.reader(csvfile, delimiter=',')
        row = next(reader)
        num_columns = len(row)
        for i in range(num_columns):
            if i != 0:
                data.wings.append(parse_wing_data(filename, i))
    return data


def write_aero_data(data: AeroData, output_path: str): #also needs to write in setup.ini
    cur_controller_idx = 0
    for i in range(len(data.wings)):
        cur_controller_idx = write_aero_wing_data(data.wings[i], output_path, i, cur_controller_idx)
