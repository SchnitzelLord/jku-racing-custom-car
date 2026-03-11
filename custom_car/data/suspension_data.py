import csv
from custom_car.data.part_suspension_data import PartSuspensionData
from custom_car.writer import Writer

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
                case 'cg_wheel_distance':
                    data.front_suspension.cg_wheel_distance_meter = float(row[1])
                    data.back_suspension.cg_wheel_distance_meter = float(row[2])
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
                case 'bump_stop_up':
                    data.front_suspension.bump_stop_up_distance = float(row[1])
                    data.back_suspension.bump_stop_up_distance = float(row[2])
                    data.heaveFront.bump_stop_up_distance = float(row[3])
                case 'bump_stop_down':
                    data.front_suspension.bump_stop_down_distance = float(row[1])
                    data.back_suspension.bump_stop_down_distance = float(row[2])
                    data.heaveFront.bump_stop_down_distance = float(row[3])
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
    writer = Writer(output_path + 'suspension.ini')
    writer.load()
    writer.set_multiple_values('BASIC', ['WHEELBASE', 'CG_LOCATION'], [data.wheelbase_meter, data.front_weight_distribution_percentage])
    writer.set_multiple_values('ARB', ['FRONT', 'REAR'], [data.ARB_stiffness_front_Nm, data.ARB_stiffness_back_Nm])
    writer.save()
    write_part_suspension_data(data.front_suspension, output_path, 'FRONT')
    write_part_suspension_data(data.heaveFront, output_path, 'HEAVE_FRONT')
    write_part_suspension_data(data.back_suspension, output_path, 'REAR')

def get_suspension_type(in_type: str) -> str:
    match in_type:
        case 'DWB' | 'wishbone' | 'double_wishbone':
            return 'DWB'
        case 'STRUT' | 'strut' | 'mcpherson' | 'McPherson' | 'mcpherson_strut':
            return 'STRUT'
        case _:
            return 'DWB'

def write_part_suspension_data(data: PartSuspensionData, output_path: str, position: str):
    writer = Writer(output_path + 'suspension.ini')
    writer.load()
    input_str = f"""
    [{position}]
    TYPE={data.type}
    BASEY={data.cg_wheel_distance_meter}
    TRACK={data.track_width_meter}
    ROD_LENGTH={data.push_rod_length_meter}
    HUB_MASS={data.sprung_mass_kg}
    RIM_OFFSET={data.rim_offset_meter}
    WBCAR_TOP_FRONT=0.500, 0.100, 0.110			; Top front car side wishbone attach point
    WBCAR_TOP_REAR=0.500, 0.100, -0.110			; Top rear car side wishbone attach point
    WBCAR_BOTTOM_FRONT=0.500, -0.100, 0.110		; Bottom front car side wishbone attach point
    WBCAR_BOTTOM_REAR=0.500, -0.100, -0.110		; Bottom rear car side wishbone attach point
    WBTYRE_TOP=0.120, 0.100, -0.0108			; Top tyre side wishbone attach point
    WBTYRE_BOTTOM=0.090, -0.110, 0.0067			; Bottom tyre side wishbone attach point
    WBCAR_STEER=0.5000, 0.100, 0.168			; Steering rod car side attach point
    WBTYRE_STEER=0.120, 0.100, 0.0836			; Steering rod tyre side attach point
    TOE_OUT={data.toe_out_meter}
    STATIC_CAMBER={data.static_camber_degrees}
    SPRING_RATE={data.spring_rate_Nm}
    PROGRESSIVE_SPRING_RATE={data.progressive_spring_rate_Nm}
    BUMP_STOP_RATE={data.bump_stop_spring_rate_Nm}
    BUMPSTOP_UP={data.bump_stop_up_distance}
    BUMPSTOP_DN={data.bump_stop_down_distance}
    PACKER_RANGE={data.total_movement_range}
    DAMP_BUMP={data.damper_wheel_rate_stiffness_slow_compression}
    DAMP_FAST_{data.damper_wheel_rate_stiffness_fast_compression}
    DAMP_FAST_BUMPTHRESHOLD=0					; Damper bump slow/fast threshold in seconds
    DAMP_REBOUND={data.damper_wheel_rate_stiffness_slow_rebound}
    DAMP_FAST_REBOUND={data.damper_wheel_rate_stiffness_fast_rebound}
    DAMP_FAST_REBOUNDTHRESHOLD=0
    """
    if position == 'FRONT':
        writer.insert_after_section('ARB', input_str)
    elif position == 'HEAVE_FRONT':
        writer.insert_after_section('FRONT', input_str)
    elif position == 'REAR':
        writer.insert_after_section('HEAVE_FRONT', input_str)
    else:
        print('error')
    writer.save()