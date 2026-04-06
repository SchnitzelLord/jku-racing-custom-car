import csv
from pathlib import Path
from custom_car.writer import Writer


class ElectronicsData:
    """
    A data class that stores all of the necessary electronics data.
    """
    def __init__(self):
        """
        Creates a new ElectronicsData object.
        """
        self.has_ABS: bool = False
        self.ABS_present: int = 0
        self.ABS_slip_ratio_limit: float = 0.0
        self.ABS_active: int = 0
        self.ABS_pulse_frequency_Hz: float = 0.0
        self.has_TC: bool = False
        self.TC_present: int = 0
        self.TC_slip_ratio_limit: float = 0.0
        self.TC_active: int = 0
        self.TC_active_value: int = 0
        self.TC_pulse_frequency_Hz: float = 0.0
        self.TC_min_speed_kmh: float = 0.0
        self.has_EDL: bool = False
        self.EDL_present: int = 0
        self.EDL_active: int = 0
        self.EDL_active_value: int = 0
        self.EDL_max_brake_torque_power: float = 0.0
        self.EDL_max_brake_torque_coast: float = 0.0
        self.EDL_brake_torque_power: float = 0.0
        self.EDL_brake_torque_coast: float = 0.0
        self.EDL_dead_zone_power: float = 0.0
        self.EDL_dead_zone_coast: float = 0.0


def parse_electronics_data(filename: Path) -> ElectronicsData:
    """
    Reads the electronics data from the specified file and returns an ElectronicsData object.

    :param filename: The file to read from.
    :return: A data object containing the electronics data.
    """
    data = ElectronicsData()
    with open(filename) as csvfile:
        reader = csv.reader(csvfile)
        next(reader)
        for row in reader:
            match row[0]:
                case 'ABS':
                    if str(row[1]) == 'True':
                        data.has_ABS = True
                        data.ABS_present = 1
                case 'ABS_slip_ratio_limit':
                    if data.has_ABS:
                        data.ABS_slip_ratio_limit = float(row[1])
                case 'ABS_active_at_start':
                    if data.has_ABS and str(row[1]) == 'True':
                        data.ABS_active = 1
                case 'ABS_pulse_frequency':
                    if data.has_ABS:
                        data.ABS_pulse_frequency_Hz = float(row[1])
                case 'TC':
                    if str(row[1]) == 'True':
                        data.has_TC = True
                case 'TC_slip_ratio_limit':
                    if data.has_TC:
                        data.TC_slip_ratio_limit = float(row[1])
                case 'TC_active_at_start':
                    if data.has_TC and str(row[1]) == 'True':
                        data.TC_active = 1
                case 'TC_pulse_frequency':
                    if data.has_TC:
                        data.TC_pulse_frequency_Hz = float(row[1])
                case 'TC_min_speed':
                    if data.has_TC:
                        data.TC_min_speed_kmh = float(row[1])
                case 'EDL':
                    if str(row[1]) == 'True':
                        data.has_EDL = True
                case 'EDL_active_at_start':
                    if data.has_EDL and str(row[1]) == 'True':
                        data.EDL_active = 1
                case 'EDL_max_brake_torque_power':
                    if data.has_EDL:
                        data.EDL_max_brake_torque_power = float(row[1])
                case 'EDL_max_brake_torque_coast':
                    if data.has_EDL:
                        data.EDL_max_brake_torque_coast = float(row[1])
                case 'EDL_brake_torque_power':
                    if data.has_EDL:
                        data.EDL_brake_torque_power = float(row[1])
                case 'EDL_brake_torque_coast':
                    if data.has_EDL:
                        data.EDL_brake_torque_coast = float(row[1])
                case 'EDL_dead_zone_power':
                    if data.has_EDL:
                        data.EDL_dead_zone_power = float(row[1])
                case 'EDL_dead_zone_coast':
                    if data.has_EDL:
                        data.EDL_dead_zone_coast = float(row[1])
                case _:
                    pass
    return data


def write_electronics_data(data: ElectronicsData, output_path: Path):
    """
    Writes the provided drivetrain data into a file in the specified output folder.

    :param data: The drivetrain data object.
    :param output_path: The path to the output folder.
    """
    try:
        writer = Writer(output_path / 'electronics.ini')
        writer.load()
        if data.has_ABS:
            writer.set_multiple_values('ABS', ['SLIP_RATIO_LIMIT', 'PRESENT', 'ACTIVE', 'RATE_HZ'],
                                       [data.ABS_slip_ratio_limit, data.ABS_present, data.ABS_active,
                                        data.ABS_pulse_frequency_Hz])
        if data.has_TC:
            writer.set_multiple_values('TRACTION_CONTROL',
                                       ['SLIP_RATIO_LIMIT', 'PRESENT', 'ACTIVE', 'RATE_HZ', 'MIN_SPEED_KMH'],
                                       [data.TC_slip_ratio_limit, data.TC_present, data.TC_active,
                                        data.TC_pulse_frequency_Hz, data.TC_min_speed_kmh])
        if data.has_EDL:
            writer.set_multiple_values('EDL',
                                       ['PRESENT', 'ACTIVE', 'MAX_SPIN_POWER', 'MAX_SPIN_COAST', 'BRAKE_TORQUE_POWER',
                                        'BRAKE_TORQUE_COAST', 'DEAD_ZONE_POWER', 'DEAD_ZONE_COAST'],
                                       [data.EDL_present, data.EDL_active, data.EDL_max_brake_torque_power,
                                        data.EDL_max_brake_torque_coast, data.EDL_brake_torque_power,
                                        data.EDL_brake_torque_coast, data.EDL_dead_zone_power,
                                        data.EDL_dead_zone_coast])
        writer.save()
    except FileNotFoundError:
        print("electronics.ini does not exist and could not be written to")
    except Exception as ex:
        print(ex)
