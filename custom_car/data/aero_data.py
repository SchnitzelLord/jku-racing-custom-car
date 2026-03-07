from wing_data import Wing
import csv

class AeroData:
    nr_of_wings: int
    wings: list[Wing]

def parse_aero_data(filename: str) -> AeroData:
    with open(filename) as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            pass

def write_aero_data(): #also needs to write in setup.ini
    pass