import csv
from pathlib import Path
from custom_car.writer import Writer

class EngineData:
    def __init__(self):
        self.horsepower: float = 0.0
        self.altitude_sensitivity: float = 0.0
        self.inertia: float = 0.0
        self.has_rev_limiter: bool = False
        self.rev_limiter: float = 0.0
        self.rev_limiter_frequency: float = 0.0
        self.idle_rpm: float = 0.0
        self.coast_rpm: float = 0.0
        self.braking_torque_Nm: float = 0.0
        self.coast_linearity: int = 0

def parse_engine_data(filename: Path) -> EngineData:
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
                    if float(row[1]) != 0:
                        data.has_rev_limiter = True
                case 'rev_limiter_frequency':
                    data.rev_limiter_frequency = float(row[1])
                case 'idle_rpm':
                    data.idle_rpm = float(row[1])
                case 'coast_rpm':
                    data.coast_rpm = float(row[1])
                case 'braking_torque_at_coast':
                    data.braking_torque_Nm = float(row[1])
                case _:
                    pass
    data.coast_linearity = 0
    return data

def write_engine_data(data: EngineData, output_path: Path):
    try:
        writer = Writer(output_path / 'engine.ini')
        writer.load()
        writer.set_multiple_values('ENGINE_DATA', ['ALTITUDE_SENSITIVITY', 'INERTIA', 'LIMITER', 'LIMITER_HZ', 'MINIMUM',], [data.altitude_sensitivity, data.inertia, data.rev_limiter, data.rev_limiter_frequency, data.idle_rpm])
        writer.set_multiple_values('COAST_REF', ['RPM', 'TORQUE', 'NON_LINEARITY'], [data.coast_rpm, data.braking_torque_Nm, data.coast_linearity])
        writer.save()
    except FileNotFoundError:
        print("engine.ini does not exist and could not be written to")
    except Exception as ex:
        print(ex)