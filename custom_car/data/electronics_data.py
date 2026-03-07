import csv


class ElectronicsData:
    has_ABS: bool
    ABS_slips_ratio_limit: float
    ABS_active: bool
    ABS_pulse_frequency_Hz: float
    has_TC: bool
    TC_slip_ratio_limit: float
    TC_active: bool
    TC_pulse_frequency_Hz: float
    TC_min_speed_kmh: float
    has_EDL: bool
    EDL_active: bool
    EDL_max_brake_torque: float
    EDL_torque_coast: float
    EDL_dead_zone: float

def parse_electronics_data(filename: str) -> ElectronicsData:
    data = ElectronicsData()
    with open(filename) as csvfile:
        csvreader = csv.reader(csvfile)
        next(reader)
        for row in csvreader:
            match row[0]:
                case 'ABS':
                    if str(row[1]) == 'yes':
                        data.has_ABS = True
                    else:
                        data.has_ABS = False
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
                    else:
                        data.has_C = False
                case 'TC_slip_ratio_limit':
                    if data.has_TC:
                        data.TC_slip_ratio_limit = float(row[1])
                case 'TC_active_at_start':
                    if data.has_TC:
                        data.TC_active = True
                    else:
                        data.TC_active = False
                case 'TC_pulse_frequency':
                    if data.has_TC:
                        data.TC_pulse_frequency_Hz = float(row[1])
                case 'TC_min_speed':
                    if data.has_TC:
                        data.TC_min_speed_kmh = float(row[1])
                case 'EDL':
                    if str(row[1]) == 'yes':
                        data.has_EDL = True
                    else:
                        data.has_EDL = False
                case 'EDL_active_at_start':
                    if data.has_EDL and str(row[1]) == 'yes':
                        data.EDL_active = True
                    else:
                        data.EDL_active = False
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


def write_electronics_data():
    pass