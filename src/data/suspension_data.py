import csv
from pathlib import Path
from textwrap import dedent

from src.data.part_suspension_data import PartSuspensionData
from src.occ.occ_data import OccSusData
from src.writer import Writer


class SuspensionData:
    """
    A data class that stores all of the necessary suspension data.
    """
    def __init__(self):
        self.wheelbase_meter: float = 0.0
        self.front_weight_distribution_percentage: float = 0.0
        self.ARB_stiffness_front_Nm: float = 0.0
        self.ARB_stiffness_back_Nm: float = 0.0
        self.hasHeave = True
        self.front_suspension: PartSuspensionData = PartSuspensionData()
        self.back_suspension: PartSuspensionData = PartSuspensionData()
        self.heaveFront: PartSuspensionData = PartSuspensionData()


def parse_suspension_data(filename: Path) -> SuspensionData:
    """
    Reads the suspension data from the specified file and returns a SuspensionData object. Expects three columns for front, rear and heave front to be present.

    :param filename: The file to read from.
    :return: A data object containing the suspension data.
    """
    data = SuspensionData()
    with open(filename) as csvfile:
        reader = csv.reader(csvfile)
        next(reader)
        for row in reader:
            match row[0]:
                case 'wheelbase':
                    data.wheelbase_meter = float(row[1])
                    if float(row[3]) == 0:
                        data.hasHeave = False
                case 'front_weight':
                    data.front_weight_distribution_percentage = float(row[1])
                case 'ARB_stiffness':
                    data.ARB_stiffness_front_Nm = float(row[1])
                    data.ARB_stiffness_back_Nm = float(row[2])
                case 'cg_wheel_distance':
                    data.front_suspension.cg_wheel_distance_meter = float(row[1])
                    data.back_suspension.cg_wheel_distance_meter = float(row[2])
                case 'track_width':
                    data.front_suspension.track_width_meter = float(row[1])
                    data.back_suspension.track_width_meter = float(row[2])
                case 'push_rod':
                    data.front_suspension.push_rod_length_meter = float(row[1])
                    data.back_suspension.push_rod_length_meter = float(row[2])
                    if data.hasHeave:
                        data.heaveFront.push_rod_length_meter = float(row[3])
                case 'sprung_mass':
                    data.front_suspension.sprung_mass_kg = float(row[1])
                    data.back_suspension.sprung_mass_kg = float(row[2])
                case 'rim_offset':
                    data.front_suspension.rim_offset_meter = float(row[1])
                    data.back_suspension.rim_offset_meter = float(row[2])
                case 'toe_out':
                    data.front_suspension.toe_out_meter = float(row[1])
                    data.back_suspension.toe_out_meter = float(row[2])
                case 'static_camber':
                    data.front_suspension.static_camber_degrees = float(row[1])
                    data.back_suspension.static_camber_degrees = float(row[2])
                case 'spring_rate':
                    data.front_suspension.spring_rate_Nm = float(row[1])
                    data.back_suspension.spring_rate_Nm = float(row[2])
                    if data.hasHeave:
                        data.heaveFront.spring_rate_Nm = float(row[3])
                case 'progressive_spring_rate':
                    data.front_suspension.progressive_spring_rate_Nm = float(row[1])
                    data.back_suspension.progressive_spring_rate_Nm = float(row[2])
                    if data.hasHeave:
                        data.heaveFront.progressive_spring_rate_Nm = float(row[3])
                case 'bump_stop_spring_rate':
                    data.front_suspension.bump_stop_spring_rate_Nm = float(row[1])
                    data.back_suspension.bump_stop_spring_rate_Nm = float(row[2])
                    if data.hasHeave:
                        data.heaveFront.bump_stop_spring_rate_Nm = float(row[3])
                case 'bump_stop_up':
                    data.front_suspension.bump_stop_up_distance = float(row[1])
                    data.back_suspension.bump_stop_up_distance = float(row[2])
                    if data.hasHeave:
                        data.heaveFront.bump_stop_up_distance = float(row[3])
                case 'bump_stop_down':
                    data.front_suspension.bump_stop_down_distance = float(row[1])
                    data.back_suspension.bump_stop_down_distance = float(row[2])
                    if data.hasHeave:
                        data.heaveFront.bump_stop_down_distance = float(row[3])
                case 'packer_range':
                    data.front_suspension.total_movement_range = float(row[1])
                    data.back_suspension.total_movement_range = float(row[2])
                    if data.hasHeave:
                        data.heaveFront.total_movement_range = float(row[3])
                case 'damper_wheel_rate_stiffness_slow_compression':
                    data.front_suspension.damper_wheel_rate_stiffness_slow_compression = float(row[1])
                    data.back_suspension.damper_wheel_rate_stiffness_slow_compression = float(row[2])
                    if data.hasHeave:
                        data.heaveFront.damper_wheel_rate_stiffness_slow_compression = float(row[3])
                case 'damper_wheel_rate_stiffness_fast_compression':
                    data.front_suspension.damper_wheel_rate_stiffness_fast_compression = float(row[1])
                    data.back_suspension.damper_wheel_rate_stiffness_fast_compression = float(row[2])
                    if data.hasHeave:
                        data.heaveFront.damper_wheel_rate_stiffness_fast_compression = float(row[3])
                case 'damper_wheel_threshold':
                    data.front_suspension.damper_wheel_threshold = float(row[1])
                    data.front_suspension.damper_wheel_threshold = float(row[2])
                    if data.hasHeave:
                        data.front_suspension.damper_wheel_threshold = float(row[3])
                case 'damper_wheel_rate_stiffness_slow_rebound':
                    data.front_suspension.damper_wheel_rate_stiffness_slow_rebound = float(row[1])
                    data.back_suspension.damper_wheel_rate_stiffness_slow_rebound = float(row[2])
                    if data.hasHeave:
                        data.heaveFront.damper_wheel_rate_stiffness_slow_rebound = float(row[3])
                case 'damper_wheel_rate_stiffness_fast_rebound':
                    data.front_suspension.damper_wheel_rate_stiffness_fast_rebound = float(row[1])
                    data.back_suspension.damper_wheel_rate_stiffness_fast_rebound = float(row[2])
                    if data.hasHeave:
                        data.heaveFront.damper_wheel_rate_stiffness_fast_rebound = float(row[3])
                case 'damper_wheel_rebound_threshold':
                    data.front_suspension.damper_wheel_rebound_threshold = float(row[1])
                    data.front_suspension.damper_wheel_rebound_threshold = float(row[2])
                    if data.hasHeave:
                        data.front_suspension.damper_wheel_rebound_threshold = float(row[3])
                case _:
                    pass
    return data


def write_suspension_data(data: SuspensionData, output_path: Path, front_data: OccSusData, back_data: OccSusData):
    """
    Writes the entire suspension data into a file in the specified output folder. First, it replaces some overarching values and then calls the necessary functions for front, rear and heave front.

    :param data: The suspension data object.
    :param output_path: The path to the output folder.
    :param front_data: The front suspension data that was gathered using selection in the GUI.
    :param back_data: The rear suspension data that was gathered using selection in the GUI.
    """
    writer = Writer(output_path / 'suspensions.ini')
    writer.load()
    writer.set_multiple_values('BASIC', ['WHEELBASE', 'CG_LOCATION'],
                               [data.wheelbase_meter, data.front_weight_distribution_percentage])
    writer.set_multiple_values('ARB', ['FRONT', 'REAR'], [data.ARB_stiffness_front_Nm, data.ARB_stiffness_back_Nm])
    writer.save()
    write_part_suspension_data(data.front_suspension, output_path, 'FRONT', front_data, data.hasHeave)
    if data.hasHeave:
        write_part_suspension_data(data.heaveFront, output_path, 'HEAVE_FRONT', OccSusData(), True)
    write_part_suspension_data(data.back_suspension, output_path, 'REAR', back_data, data.hasHeave)


def write_part_suspension_data(data: PartSuspensionData, output_path: Path, position: str, sus_data: OccSusData, has_heave: bool):
    """
    Inserts the correct section for the current part of the suspension data into a file in the specified output folder.

    :param data: The suspension data object.
    :param output_path: The path to the output folder.
    :param position: The part of the suspension that is supposed to be written. Can be "FRONT", "REAR" or "HEAVE_FRONT".
    :param sus_data: The suspension data that was gathered using selection in the GUI.
    :param has_heave: Whether or not the heave front section exists.
    """
    try:
        writer = Writer(output_path / 'suspensions.ini')
        writer.load()
        if sus_data.isDWB:
            data.type = 'DWB'
        else:
            data.type = 'STRUT'
        if sus_data.isDWB:
            dwb_strut_string = f"""\
            WBCAR_TOP_FRONT={','.join(map(str, sus_data.WB_top_front))}
            WBCAR_TOP_REAR={','.join(map(str, sus_data.WB_top_rear))}
            WBCAR_BOTTOM_FRONT={','.join(map(str, sus_data.WB_bottom_front))}
            WBCAR_BOTTOM_REAR={','.join(map(str, sus_data.WB_bottom_rear))}
            WBTYRE_TOP={','.join(map(str, sus_data.WB_tyre_top))}
            WBTYRE_BOTTOM={','.join(map(str, sus_data.WB_tyre_bottom))}
            WBCAR_STEER={','.join(map(str, sus_data.WB_steer))}
            WBTYRE_STEER={','.join(map(str, sus_data.WB_tyre_steer))}"""
        else:
            dwb_strut_string = f"""\
            STRUT_CAR={','.join(map(str, sus_data.STRUT_car))}
            STRUT_TYRE={','.join(map(str, sus_data.STRUT_tyre))}
            WBCAR_BOTTOM_FRONT={','.join(map(str, sus_data.WB_bottom_front))}
            WBCAR_BOTTOM_REAR={','.join(map(str, sus_data.WB_bottom_rear))}
            WBTYRE_BOTTOM={','.join(map(str, sus_data.WB_tyre_bottom))}
            WBCAR_STEER={','.join(map(str, sus_data.WB_steer))}
            WBTYRE_STEER={','.join(map(str, sus_data.WB_tyre_steer))}"""
        # very disgusting string indentation, but it is (currently) the only way for it to be correctly indented in the file
        input_str = dedent(f"""
            [{position}]
            TYPE={data.type}
            BASEY={data.cg_wheel_distance_meter}
            TRACK={data.track_width_meter}
            ROD_LENGTH={data.push_rod_length_meter}
            HUB_MASS={data.sprung_mass_kg}
            RIM_OFFSET={data.rim_offset_meter}
{dwb_strut_string}
            TOE_OUT={data.toe_out_meter}
            STATIC_CAMBER={data.static_camber_degrees}
            SPRING_RATE={data.spring_rate_Nm}
            PROGRESSIVE_SPRING_RATE={data.progressive_spring_rate_Nm}
            BUMP_STOP_RATE={data.bump_stop_spring_rate_Nm}
            BUMPSTOP_UP={data.bump_stop_up_distance}
            BUMPSTOP_DN={data.bump_stop_down_distance}
            PACKER_RANGE={data.total_movement_range}
            DAMP_BUMP={data.damper_wheel_rate_stiffness_slow_compression}
            DAMP_FAST={data.damper_wheel_rate_stiffness_fast_compression}
            DAMP_FAST_BUMPTHRESHOLD={data.damper_wheel_threshold}
            DAMP_REBOUND={data.damper_wheel_rate_stiffness_slow_rebound}
            DAMP_FAST_REBOUND={data.damper_wheel_rate_stiffness_fast_rebound}
            DAMP_FAST_REBOUNDTHRESHOLD={data.damper_wheel_rebound_threshold}
        """)
        heave_str = dedent(f"""
        [{position}]
        SPRING_RATE={data.spring_rate_Nm}
        PROGRESSIVE_SPRING_RATE={data.progressive_spring_rate_Nm}
        BUMP_STOP_RATE={data.bump_stop_spring_rate_Nm}
        BUMPSTOP_UP={data.bump_stop_up_distance}
        BUMPSTOP_DN={data.bump_stop_down_distance}
        PACKER_RANGE={data.total_movement_range}
        DAMP_BUMP={data.damper_wheel_rate_stiffness_slow_compression}
        DAMP_FAST={data.damper_wheel_rate_stiffness_fast_compression}
        DAMP_FAST_BUMPTHRESHOLD={data.damper_wheel_threshold}
        DAMP_REBOUND={data.damper_wheel_rate_stiffness_slow_rebound}
        DAMP_FAST_REBOUND={data.damper_wheel_rate_stiffness_fast_rebound}
        DAMP_FAST_REBOUNDTHRESHOLD={data.damper_wheel_rebound_threshold}
        
        """)

        if position == 'FRONT':
            writer.insert_after_section('ARB', input_str)
        elif position == 'HEAVE_FRONT':
            writer.insert_after_section('FRONT', heave_str)
        elif position == 'REAR':
            if has_heave:
                writer.insert_after_section('HEAVE_FRONT', input_str)
            else:
                writer.insert_after_section('FRONT', input_str)
        else:
            print('error')
        writer.save()
    except FileNotFoundError:
        print('suspensions.ini does not exist and could not be written to')
    except Exception as ex:
        print(ex)
