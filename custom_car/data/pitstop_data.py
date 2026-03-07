import csv

class Pitstop:
    tire_change_time_sec: float
    battery_charge_per_sec: float

def parse_pitstop_data(filename: str) -> Pitstop:
    data = Pitstop()
    with open(filename) as csvfile:
        reader = csv.reader(csvfile)
        next(reader)
        for row in reader:
            match row[0]:
                case 'tire_change_time_sec':
                    data.tire_change_time_sec = float(row[1])
                case 'battery_charge_per_sec':
                    data.battery_charge_per_sec = float(row[1])
                case _:
                    pass
    return data


def write_pitstop_data():
    pass