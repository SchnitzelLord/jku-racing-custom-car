import csv


class ElectronicsData:
    def __init__(self):
        self.has_ABS: bool = False
        self.ABS_slips_ratio_limit: float = 0.0
        self.ABS_active: bool = False
        self.ABS_pulse_frequency_Hz: float = 0.0
        self.has_TC: bool = False
        self.TC_slip_ratio_limit: float = 0.0
        self.TC_active: bool = False
        self.TC_pulse_frequency_Hz: float = 0.0
        self.TC_min_speed_kmh: float = 0.0
        self. has_EDL: bool = False
        self.EDL_active: bool = False
        self.EDL_max_brake_torque: float = 0.0
        self.EDL_torque_coast: float = 0.0
        self.EDL_dead_zone: float = 0.0

def parse_electronics_data(filename: str) -> ElectronicsData:
    data = ElectronicsData()
    with open(filename) as csvfile:
        reader = csv.reader(csvfile)
        next(reader)
        for row in reader:
            match row[0]:
                case 'ABS':
                    if str(row[1]) == 'yes':
                        data.has_ABS = True
                case 'ABS_slips_ratio_limit':
                    if data.has_ABS:
                        data.ABS_slips_ratio_limit = float(row[1])
                case 'ABS_active_at_start':
                    if data.has_ABS and str(row[1]) == 'yes':
                        data.ABS_active = True
                    else:
                        data.ABS_active = False
                case 'ABS_pulse_frequency':
                    if data.has_ABS:
                        data.ABS_pulse_frequency_Hz = float(row[1])
                case 'TC':
                    if str(row[1]) == 'yes':
                        data.has_TC = True
                case 'TC_slip_ratio_limit':
                    if data.has_TC:
                        data.TC_slip_ratio_limit = float(row[1])
                case 'TC_active_at_start':
                    if data.has_TC:
                        data.TC_active = True
                case 'TC_pulse_frequency':
                    if data.has_TC:
                        data.TC_pulse_frequency_Hz = float(row[1])
                case 'TC_min_speed':
                    if data.has_TC:
                        data.TC_min_speed_kmh = float(row[1])
                case 'EDL':
                    if str(row[1]) == 'yes':
                        data.has_EDL = True
                case 'EDL_active_at_start':
                    if data.has_EDL and str(row[1]) == 'yes':
                        data.EDL_active = True
                case 'EDL_max_brake_torque':
                    if data.has_EDL:
                        data.EDL_max_brake_torque = float(row[1])
                case 'EDL_torque_coast':
                    if data.has_EDL:
                        data.EDL_torque_coast = float(row[1])
                case 'EDL_dead_zone':
                    if data.has_EDL:
                        data.EDL_dead_zone = float(row[1])
                case _:
                    pass
    return data


def write_electronics_data(data: ElectronicsData):
    pass