import csv
from custom_car.data.part_suspension_data import PartSuspensionData

class SuspensionData:
    def __init__(self):
        self.wheelbase_meter: float = 0.0
        self.front_weight_distribution_percentage: float = 0.0
        self.ARB_stiffness_front_Nm: float = 0.0
        self.ARB_stiffness_back_Nm: float = 0.0
        self.front_suspension: PartSuspensionData = PartSuspensionData()
        self.back_suspension: PartSuspensionData = PartSuspensionData()
        self.heaveFront: PartSuspensionData = PartSuspensionData()

def parse_suspension_data(filename: str) -> SuspensionData:
    data = SuspensionData()
    with open(filename) as csvfile:
        reader = csv.reader(csvfile)
        next(reader)
        for row in reader:
            match row[0]:
                case 'wheelbase':
                    data.wheelbase_meter = float(row[1])
                case 'front_weight':
                    data.front_weight_distribution_percentage = float(row[1])
                case 'ARB_stiffness':
                    data.ARB_stiffness_front_Nm = float(row[1])
                    data.ARB_stiffness_back_Nm = float(row[2])
                case 'type':
                    data.front_suspension.type = get_suspension_type(str(row[1]))
                    data.back_suspension.type = get_suspension_type(str(row[2]))
                case 'cog_wheel_distance':
                    data.front_suspension.cog_wheel_distance_meter = float(row[1])
                    data.back_suspension.cog_wheel_distance_meter = float(row[2])
                case 'track_width':
                    data.front_suspension.track_width_meter = float(row[1])
                    data.back_suspension.track_width_meter = float(row[2])
                case 'push_rod':
                    data.front_suspension.push_rod_length_meter = float(row[1])
                    data.back_suspension.push_rod_length_meter = float(row[2])
                    data.heaveFront.push_rod_length_meter = float(row[3])
                case 'sprung_mass':
                    data.front_suspension.sprung_mass_kg = float(row[1])
                    data.back_suspension.sprung_mass_kg = float(row[2])
                case 'rim_offset':
                    data.front_suspension.rim_offset_meter = float(row[1])
                    data.back_suspension.rim_offset_meter = float(row[2])
                # insert WB/strut data here
                case 'toe_out':
                    data.front_suspension.toe_out_meter = float(row[1])
                    data.back_suspension.toe_out_meter = float(row[2])
                case 'static_camber':
                    data.front_suspension.static_camber_degrees = float(row[1])
                    data.back_suspension.static_camber_degrees = float(row[2])
                case 'spring_rate':
                    data.front_suspension.spring_rate_Nm = float(row[1])
                    data.back_suspension.spring_rate_Nm = float(row[2])
                    data.heaveFront.spring_rate_Nm = float(row[3])
                case 'progressive_spring_rate':
                    data.front_suspension.progressive_spring_rate_Nm = float(row[1])
                    data.back_suspension.progressive_spring_rate_Nm = float(row[2])
                    data.heaveFront.progressive_spring_rate_Nm = float(row[3])
                case 'bump_stop_spring_rate':
                    data.front_suspension.bump_stop_spring_rate_Nm = float(row[1])
                    data.back_suspension.bump_stop_spring_rate_Nm = float(row[2])
                    data.heaveFront.bump_stop_spring_rate_Nm = float(row[3])
                case 'total_movement_range':
                    data.front_suspension.total_movement_range = float(row[1])
                    data.back_suspension.total_movement_range = float(row[2])
                    data.heaveFront.total_movement_range = float(row[3])
                case 'damper_wheel_rate_stiffness_slow_compression':
                    data.front_suspension.damper_wheel_rate_stiffness_slow_compression = float(row[1])
                    data.back_suspension.damper_wheel_rate_stiffness_slow_compression = float(row[2])
                    data.heaveFront.damper_wheel_rate_stiffness_slow_compression = float(row[3])
                case 'damper_wheel_rate_stiffness_fast_compression':
                    data.front_suspension.damper_wheel_rate_stiffness_fast_compression = float(row[1])
                    data.back_suspension.damper_wheel_rate_stiffness_fast_compression = float(row[2])
                    data.heaveFront.damper_wheel_rate_stiffness_fast_compression = float(row[3])
                case 'damper_wheel_rate_stiffness_slow_rebound':
                    data.front_suspension.damper_wheel_rate_stiffness_slow_rebound = float(row[1])
                    data.back_suspension.damper_wheel_rate_stiffness_slow_rebound = float(row[2])
                    data.heaveFront.damper_wheel_rate_stiffness_slow_rebound = float(row[3])
                case 'damper_wheel_rate_stiffness_fast_rebound':
                    data.front_suspension.damper_wheel_rate_stiffness_fast_rebound = float(row[1])
                    data.back_suspension.damper_wheel_rate_stiffness_fast_rebound = float(row[2])
                    data.heaveFront.damper_wheel_rate_stiffness_fast_rebound = float(row[3])
                case _:
                    pass
    return data



def write_suspension_data(data: SuspensionData, output_path: str):
    pass

def get_suspension_type(in_type: str) -> str:
    match in_type:
        case 'DWB' | 'wishbone' | 'double_wishbone':
            return 'DWB'
        case 'STRUT' | 'strut' | 'mcpherson' | 'McPherson' | 'mcpherson_strut':
            return 'STRUT'
        case _:
            return 'DWB'