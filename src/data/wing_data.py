import csv
from pathlib import Path
from textwrap import dedent

from src.writer import Writer


class Wing:
    """
    A data class that stores all of the necessary information about one wing.
    """
    def __init__(self):
        self.name: str = ''
        self.length: float = 0.0
        self.width: float = 0.0
        self.position: list[float] = []  # need to read position
        self.starting_angle_degrees: float = 0.0
        self.is_movable: bool = False
        self.combinator_mode: str = ''
        self.max_angle: float = 0.0
        self.min_angle: float = 0.0


def parse_wing_data(filename: Path, cur_column: int) -> Wing:
    """
    Reads the tyre data from the specified file and column and returns a Wing object.

    :param filename: The file to read from.
    :param cur_column: The column of the file that contains data for this wing.
    :return: A data object containing the tyre data.
    """
    data = Wing()
    with open(filename) as csvfile:
        reader = csv.reader(csvfile)
        next(reader)
        for row in reader:
            match row[0]:
                case 'name':
                    data.name = row[cur_column]
                case 'length':
                    data.length = float(row[cur_column])
                case 'span':
                    data.width = float(row[cur_column])
                case 'movable':
                    if str(row[cur_column]) == 'True':
                        data.is_movable = True
                case 'starting_angle':
                    data.starting_angle_degrees = float(row[cur_column])
                case 'max_angle':
                    if data.is_movable:
                        data.max_angle = float(row[cur_column])
                case 'min_angle':
                    if data.is_movable:
                        data.min_angle = float(row[cur_column])
                case _:
                    pass
    data.combinator_mode = 'ADD'
    return data


def write_aero_wing_data(data: Wing, output_path: Path, cur_wing_idx: int, cur_controller_idx: int) -> int:
    """
    Writes the provided wing data to a file in the specified output folder.

    :param data: The wing data object.
    :param output_path: The path to the output folder.
    :param cur_wing_idx: The index of the current wing in the internal wing list of the AeroData object.
    :param cur_controller_idx: The index of the current controller that is synced over all wings.
    :return: The new controller index.
    """
    try:
        #write_setup_wing_data(data, output_path, cur_wing_idx)
        writer = Writer(output_path / 'aero.ini')
        writer.load()
        input_str = dedent(f"""
        [WING_{cur_wing_idx}]
        NAME={data.name}
        CHORD={data.length}
        SPAN={data.width}
        POSITION={','.join(map(str, data.position))}
        LUT_AOA_CL=wing_{data.name.lower()}_AOA_CL.lut
        LUT_GH_CL=height_{data.name.lower()}_GH_CL.lut							
        CL_GAIN=1.0
        LUT_AOA_CD=wing_{data.name.lower()}_AOA_CD.lut
        LUT_GH_CD=height_{data.name.lower()}_GH_CD.lut							; Height aero drag multiplier table
        CD_GAIN=1.0
        ANGLE={data.starting_angle_degrees}
        ZONE_FRONT_CL=0     ; CL=CL/(1.0+ZONE_0_CL*DAMAGE)
        ZONE_FRONT_CD=0    ; CD=CD*(1.0+ZONE_0_CD*DAMAGE)
        ZONE_REAR_CL=0     ; CL=CL/(1.0+ZONE_0_CL*DAMAGE)
        ZONE_REAR_CD=0     ; CD=CD*(1.0+ZONE_0_CD*DAMAGE)
        ZONE_LEFT_CL=0     ; CL=CL/(1.0+ZONE_0_CL*DAMAGE)
        ZONE_LEFT_CD=0.01     ; CD=CD*(1.0+ZONE_0_CD*DAMAGE)
        ZONE_RIGHT_CL=0     ; CL=CL/(1.0+ZONE_0_CL*DAMAGE)
        ZONE_RIGHT_CD=0.01     ; CD=CD*(1.0+ZONE_0_CD*DAMAGE)
        YAW_CL_GAIN=-0.0
        
        """)
        if cur_wing_idx == 0:
            writer.insert_after_section('HEADER', input_str)
        else:
            writer.insert_after_section(f'WING_{cur_wing_idx - 1}', input_str)
        if data.is_movable:
            input_brake = dedent(f"""
            [DYNAMIC_CONTROLLER_{cur_controller_idx}]					
            WING={cur_wing_idx}									
            COMBINATOR={data.combinator_mode}							    
            INPUT=BRAKE								    
            LUT=wing_{data.name}_controller_brake.lut			
            FILTER=0.90								    
            UP_LIMIT={data.max_angle}								
            DOWN_LIMIT={data.min_angle}
            
            """)
            cur_controller_idx += 1
            input_speed = dedent(f"""
            [DYNAMIC_CONTROLLER_{cur_controller_idx}]					
            WING={cur_wing_idx}									
            COMBINATOR={data.combinator_mode}							    
            INPUT=SPEED_KMH							    
            LUT=wing_{data.name}_controller_speed.lut			
            FILTER=0.90								    
            UP_LIMIT={data.max_angle}								
            DOWN_LIMIT={data.min_angle}
            
            """)
            writer.insert_after_section(f'WING_{cur_wing_idx}', input_brake)
            writer.insert_after_section(f'DYNAMIC_CONTROLLER_{cur_controller_idx - 1}', input_speed)
        writer.save()
    except FileNotFoundError:
        print("aero.ini does not exist and could not be written to")
    except Exception as ex:
        print(ex)
    finally:
        return cur_controller_idx + 1


def write_setup_wing_data(data: Wing, output_path: Path, cur_wing_idx: int):
    """
    Writes the provided data into setup.ini. This is necessary if the wings should be adjustable in-game.

    :param data: The wing data object.
    :param output_path: The path to the output folder.
    :param cur_wing_idx: The index of the current wing in the internal wing list of the AeroData object.
    """
    try:
        writer = Writer(output_path / "setup.ini")
        writer.load()
        input_str = dedent(f"""
        [WING_{cur_wing_idx}]
        SHOW_CLICKS=0
        TAB=AERO
        NAME={data.name}
        MIN=-999999999
        MAX=999999999
        STEP=1
        POS_X=0.5
        POS_Y=4
        HELP=HELP_REAR_WING
        """)
        writer.insert_after_section('GEARS', input_str)
        writer.save()
    except FileNotFoundError:
        print("setup.ini does not exist and could not be written to")
    except Exception as ex:
        print(ex)
