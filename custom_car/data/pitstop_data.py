import csv
from custom_car.writer import Writer

class Pitstop:
    def __init__(self):
        self.has_data = False
        self.tire_change_time_sec: float = 0.0
        self.battery_charge_per_sec: float = 0.0

def parse_pitstop_data(filename: str) -> Pitstop:
    data = Pitstop()
    with open(filename) as csvfile:
        reader = csv.reader(csvfile)
        next(reader)
        for row in reader:
            data.has_data = True
            match row[0]:
                case 'tire_change_time_sec':
                    data.tire_change_time_sec = float(row[1])
                case 'battery_charge_per_sec':
                    data.battery_charge_per_sec = float(row[1])
                case _:
                    pass
    return data


def write_pitstop_data(data: Pitstop, output_path: str):
    if data.has_data:
        writer = Writer(output_path + 'car.ini')
        writer.load()
        writer.set_multiple_values('PIT_STOP', ['TYRE_CHANGE_TIME_SEC', 'FUEL_LITER_TIME_SEC'], [data.tire_change_time_sec, data.battery_charge_per_sec])
        writer.save()
