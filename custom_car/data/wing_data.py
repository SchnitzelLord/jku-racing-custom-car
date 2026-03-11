import csv
from pathlib import Path
from custom_car.writer import Writer

class Wing:
    def __init__(self):
        self.name: str = ''
        self.length: float = 0.0
        self.width: float = 0.0
        self.positon: list[float] = [] # need to read position
        self.starting_angle_degrees: float = 0.0
        self.is_movable: bool = False
        self.combinator_mode: str = ''
        self.max_angle: float = 0.0
        self.min_angle: float = 0.0

def parse_wing_data(filename: Path, cur_column: int) -> Wing:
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
                case 'width':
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
    combinator_mode = 'ADD'
    return data

def write_aero_wing_data(data: Wing, output_path: Path, cur_wing_idx: int, cur_controller_idx: int) -> int:
    writer = Writer(output_path / 'aero.ini')
    writer.load()
    input_str = """
    [WING_{0}]
    NAME={1}}
    CHORD={2}
    SPAN={3}
    POSITION={4}
    LUT_AOA_CL=wing_{1}_AOA_CL.lut
    LUT_GH_CL=height_{1}_CL.lut							
    CL_GAIN=1.0
    LUT_AOA_CD=wing_{1}_AOA_CD.lut
    LUT_GH_CD=height_{1}_CD.lut							; Height aero drag multiplier table
    CD_GAIN=1.0
    ANGLE={5}
    ZONE_FRONT_CL=0     ; CL=CL/(1.0+ZONE_0_CL*DAMAGE)
    ZONE_FRONT_CD=0    ; CD=CD*(1.0+ZONE_0_CD*DAMAGE)
    ZONE_REAR_CL=0     ; CL=CL/(1.0+ZONE_0_CL*DAMAGE)
    ZONE_REAR_CD=0     ; CD=CD*(1.0+ZONE_0_CD*DAMAGE)
    ZONE_LEFT_CL=0     ; CL=CL/(1.0+ZONE_0_CL*DAMAGE)
    ZONE_LEFT_CD=0.01     ; CD=CD*(1.0+ZONE_0_CD*DAMAGE)
    ZONE_RIGHT_CL=0     ; CL=CL/(1.0+ZONE_0_CL*DAMAGE)
    ZONE_RIGHT_CD=0.01     ; CD=CD*(1.0+ZONE_0_CD*DAMAGE)
    YAW_CL_GAIN=-0.0
    """.format(cur_wing_idx, data.name, data.length, data.width, data.positon, data.starting_angle_degrees)
    if cur_wing_idx == 0:
        writer.insert_after_section('HEADER', input_str)
    else:
        writer.insert_after_section(f'WING_{cur_wing_idx - 1}', input_str)
    if data.is_movable:
        input_brake = """
        [DYNAMIC_CONTROLLER_{0}]					
        WING={1}									
        COMBINATOR={2}							    
        INPUT=BRAKE								    
        LUT=wing_{3}_controller_brake.lut			
        FILTER=0.90								    
        UP_LIMIT={4}								
        DOWN_LIMIT={5}
        """.format(cur_controller_idx, cur_wing_idx, data.combinator_mode, data.name, data.max_angle, data.min_angle)
        cur_controller_idx += 1
        input_speed = """
        [DYNAMIC_CONTROLLER_{0}]					
        WING={1}									
        COMBINATOR={2}							   
        INPUT=SPEED_KMH								
        LUT=wing_{3}_controller_speed.lut			
        FILTER=0.90								    
        UP_LIMIT={4}								
        DOWN_LIMIT={5}
        """.format(cur_controller_idx, cur_wing_idx, data.combinator_mode, data.name, data.max_angle, data.min_angle)
        writer.insert_after_section(f'WING_{cur_wing_idx}', input_brake)
        writer.insert_after_section(f'DYNAMIC_CONTROLLER_{cur_controller_idx - 1}', input_speed)
    writer.save()
    return cur_controller_idx + 1


def write_setup_wing_data(data: Wing, output_path: str, cur_wing_idx: int):
    pass # possible delete function if not necessary