import os
from car_data import CarData
from aero_data import parse_aero_data
from battery_data import parse_battery_data
from engine_data import parse_engine_data
from suspension_data import parse_suspension_data

class Parser:
    data: CarData
    input: str

    def __init__(self, input: str = '../input'):
        self.input = input

    def parse_car_data(self) -> CarData:
        for file in os.scandir(self.input):
            match file.name:
                case 'aero.json':
                    self.data.aero_data = parse_aero_data()
                case 'battery.json':
                    self.data.battery_data = parse_battery_data()
                case 'engine.json':
                    self.data.engine_data = parse_engine_data()
                case 'suspension.json':
                    self.data.suspension_data = parse_suspension_data()
        return self.data
