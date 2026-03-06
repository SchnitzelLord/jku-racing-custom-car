import csv


class BatteryData:
    capacity: float
    starting_charge: float
    consumption: float

def parse_battery_data(filename: str) -> BatteryData:
    data = BatteryData()
    with open(filename) as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            match row[0]:
                case 'capacity':
                    data.capacity = float(row[1])
                    starting_charge = data.capacity
                case 'consumption':
                    data.consumption = float(row[1])

def write_battery_data():
    pass