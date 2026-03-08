from custom_car.data.wing_data import parse_wing_data, Wing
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
    csvfile.close()
    return data


def write_aero_data(): #also needs to write in setup.ini
    pass