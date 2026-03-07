import csv

class EngineData:
    horsepower: float
    altitude_sensitivity: float
    inertia: float
    has_rev_limiter: bool
    rev_limiter: float
    rev_limiter_frequency: float
    idle_rpm: float
    coast_rpm: float
    braking_torque_Nm: float
    coast_linearity: int

def parse_engine_data(filename: str) -> EngineData:
    data = EngineData()
    with open(filename) as csvfile:
        reader = csv.reader(csvfile)
        next(reader)
        for row in reader:
            match row[0]:
                case 'bhp':
                    data.horsepower = float(row[1])
                case 'altitude_sensitivity':
                    data.altitude_sensitivity = float(row[1])
                case 'inertia':
                    data.inertia = float(row[1])
                case 'rev_limiter':
                    data.rev_limiter = float(row[1])
                case 'rev_limiter_frequency':
                    data.rev_limiter_frequency = float(row[1])
                case 'idle_rpm':
                    data.idle_rpm = float(row[1])
                case 'coast_rpm':
                    data.coast_rpm = float(row[1])
                case 'braking_torque':
                    data.braking_torque_Nm = float(row[1])
                case _:
                    pass
    data.coast_linearity = 0
    return data

def write_engine_data():
    pass