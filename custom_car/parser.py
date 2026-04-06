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
from shutil import copyfile
from pathlib import Path

class Parser:
    """
    A Parser that reads the csv files in the input directory.
    """

    def __init__(self, input_str: Path = '../input', output_str: Path = '../../output/JKU_Car'):
        """
        Creates a new Parser object with the given input and output path. If none are given, the standard paths are used.

        :param input_str: The path to the input directory.
        :param output_str: The path to the output car directory.
        """
        self.data: CarData = CarData()
        self.input = input_str
        self.output = output_str

    def parse_car_data(self) -> CarData:
        """
        Searches through the parser's input directory and calls the corresponding parse function for each file it finds.
        It also copies all .lut files into the output directory.

        :return: A data object that includes all of the parsed car data.
        """
        self.data = CarData()
        for file in os.scandir(self.input):

            match file.name:
                case 'aero.csv':
                    self.data.aero_data = parse_aero_data(self.input / "aero.csv")
                case 'battery.csv':
                    self.data.battery_data = parse_battery_data(self.input / "battery.csv")
                case 'brakes.csv':
                    self.data.brake_data = parse_brake_data(self.input / "brakes.csv")
                case 'car.csv':
                    self.data.parse_general_data(self.input / "car.csv")
                case 'drivetrain.csv':
                    self.data.drivetrain_data = parse_drivetrain_data(self.input / "drivetrain.csv")
                case 'electronics.csv':
                    self.data.electronics_data = parse_electronics_data(self.input / "electronics.csv")
                case 'engine.csv':
                    self.data.engine_data = parse_engine_data(self.input / "engine.csv")
                case 'pitstop.csv':
                    self.data.pitstop_data = parse_pitstop_data(self.input / "pitstop.csv")
                case 'suspensions.csv':
                    self.data.suspension_data = parse_suspension_data(self.input / "suspensions.csv")
                case 'tyres.csv':
                    self.data.parse_tyre_data(self.input / "tyres.csv")
                case name if ".lut" in name:
                    copyfile(self.input / file.name, self.output / file.name)
                case _:
                    pass
        return self.data