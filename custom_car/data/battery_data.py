import csv


class BatteryData:
    def __init__(self):
        self.capacity: float = 0.0
        self.starting_charge: float = 0.0
        self.consumption: float = 0.0

def parse_battery_data(filename: str) -> BatteryData:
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
                    data.consumption = float(row[1])
                case _:
                    pass
    csvfile.close()
    return data

def write_battery_data():
    pass