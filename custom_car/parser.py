import os
from custom_car.data.car_data import CarData
from custom_car.data.aero_data import parse_aero_data
from custom_car.data.battery_data import parse_battery_data
from custom_car.data.brakes_data import parse_brake_data
from custom_car.data.drivetrain_data import parse_drivetrain_data
from custom_car.data.electronics_data import parse_electronics_data
from custom_car.data.engine_data import parse_engine_data
from custom_car.data.pitstop_data import parse_pitstop_data
from custom_car.data.suspension_data import parse_suspension_data

class Parser:
    data: CarData
    input: str

    def __init__(self, input: str = '../input'):
        self.input = input

    def parse_car_data(self) -> CarData:
        for file in os.scandir(self.input):
            match file.name:
                case 'aero.csv':
                    self.data.aero_data = parse_aero_data('aero.csv')
                case 'battery.csv':
                    self.data.battery_data = parse_battery_data('battery.csv')
                case 'brakes.csv':
                    self.data.brake_data = parse_brake_data('brakes.csv')
                case 'drivetrain.csv':
                    self.data.drivetrain_data = parse_drivetrain_data('drivetrain.csv')
                case 'electronics.csv':
                    self.data.electronics_data = parse_electronics_data('electronics.csv')
                case 'engine.csv':
                    self.data.engine_data = parse_engine_data('engine.csv')
                case 'pitstop.csv':
                    self.data.pitstop_data = parse_pitstop_data('pitstop.csv')
                case 'suspension.csv':
                    self.data.suspension_data = parse_suspension_data('suspension.csv')
                case _:
                    pass
        return self.data

