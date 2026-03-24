import csv
from pathlib import Path
from textwrap import dedent

from custom_car.writer import Writer

class TyreData:
    def __init__(self):
        self.name: str = ''
        self.width: float = 0.0
        self.radius_tyre: float = 0.0
        self.radius_rim: float = 0.0
        self.inertia: float = 0.0 # rim + tire + brake disc
        self.damping_rate: float = 0.0 # N sec/m
        self.spring_rate_Nm: float = 0.0
        self.speed_sensitivity: float = 0.0
        self.relaxation_length: float = 0.0
        self.rolling_resistance: float = 0.0
        self.rr_velocity: float = 0.0 # rolling resistance velocity squared
        self.slip_angle: float = 0.0
        self.dcamber_0: float = 0.0
        self.dcamber_1: float = 0.0
        self.friction_limit_angle: float = 0.0
        self.cold_pressure: float = 0.0
        self.pressure_increase_per_psi_Nm: float = 0.0
        self.flex_increase_Nm: float = 0.0
        self.rr_resistance_per_psi_Nm: float = 0.0
        self.loss_footprint_pressure_rise: float = 0.0
        self.ideal_pressure: float = 0.0
        self.fz0: float = 0.0 # average weight load of front/back tires
        self.ls_expx: float = 0.7
        self.ls_expy: float = 0.8
        self.dx_ref: float = 1.7
        self.dy_ref: float = 1.7
        self.flex_gain: float = 0.12
        self.falloff_level: float = 0.0
        self.falloff_speed: float = 1.0

        # thermal data
        self.surface_transfer: float = 0.017
        self.patch_transfer: float = 0.00027
        self.core_transfer: float = 0.00406
        self.internal_core_transfer: float = 0.00093
        self.friction_temp_K: float = 0.0
        self.rolling_resistance_temp_K: float = 0.0
        self.surface_rolling_temp_K: float = 0.0
        self.gamma_curve_slip: float = 1.2
        self.grain_gain: float = 0.6
        self.gamma_blistering_slip: float = 1.2
        self.blistering_gain: float = 0.6
        self.cool_factor: float = 0.0


def parse_tyre_data(filename: Path, cur_column: int) -> TyreData: # doesn't read all data yet
    data = TyreData()
    with open(filename) as csvfile:
        reader = csv.reader(csvfile)
        next(reader)
        for row in reader:
            match row[0]:
                case 'name':
                    data.name = row[cur_column]
                case 'width':
                    data.width = float(row[cur_column])
                case 'radius_tyre':
                    data.radius_tyre = float(row[cur_column])
                case 'radius_rim':
                    data.radius_rim = float(row[cur_column]) + 2.54 # add 1 inch = 2.54 cm
                case 'inertia':
                    data.inertia = float(row[cur_column])
                case 'damping_rate':
                    data.damping_rate = float(row[cur_column])
                case 'spring_rate':
                    data.spring_rate_Nm = float(row[cur_column])
                case 'speed_sensitivity':
                    data.speed_sensitivity = float(row[cur_column])
                case 'relaxation_length':
                    data.relaxation_length = float(row[cur_column])
                case 'rolling_resistance':
                    data.rolling_resistance = float(row[cur_column])
                case 'rr_velocity':
                    data.rr_velocity = float(row[cur_column])
                case 'slip_angle':
                    data.slip_angle = float(row[cur_column])
                case 'dcamber_0':
                    data.dcamber_0 = float(row[cur_column])
                case 'dcamber_1':
                    data.dcamber_1 = float(row[cur_column])
                case 'friction_limit_angle':
                    data.friction_limit_angle = float(row[cur_column])
                case 'cold_pressure':
                    data.cold_pressure = float(row[cur_column])
                case 'pressure_increase_per_psi':
                    data.pressure_increase_per_psi_Nm = float(row[cur_column])
                case 'flex_increase_per_psi':
                    data.flex_increase_Nm = float(row[cur_column])
                case 'rr_resistance_per_psi':
                    data.rer_resistance_per_psi_Nm = float(row[cur_column])
                case 'loss_footprint_pressure_rise':
                    data.loss_footprint_pressure_rise = float(row[cur_column])
                case 'ideal_pressure':
                    data.ideal_pressure = float(row[cur_column])
                case 'fz0':
                    data.fz0 = float(row[cur_column])
                case 'ls_expy':
                    data.ls_expy = float(row[cur_column])
                case 'ls_expx':
                    data.ls_expx = float(row[cur_column])
                case 'dx_ref':
                    data.dx_ref = float(row[cur_column])
                case 'dy_ref':
                    data.dy_ref = float(row[cur_column])
                case 'flex_gain':
                    data.flex_gain = float(row[cur_column])
                case 'falloff_level':
                    data.falloff_level = float(row[cur_column])
                case 'falloff_speed':
                    data.falloff_speed = float(row[cur_column])
                case 'surface_transfer':
                    data.surface_transfer = float(row[cur_column])
                case 'patch_transfer':
                    data.patch_transfer = float(row[cur_column])
                case 'core_transfer':
                    data.core_transfer = float(row[cur_column])
                case 'internal_core_transfer':
                    data.internal_core_transfer = float(row[cur_column])
                case 'friction_temp':
                    data.friction_temp_K = float(row[cur_column])
                case 'rolling_resistance_temp':
                    data.rolling_resistance_temp_K = float(row[cur_column])
                case 'surface_rolling_temp':
                    data.surface_rolling_temp_K = float(row[cur_column])
                case 'gamma_curve_slip':
                    data.gamma_curve_slip = float(row[cur_column])
                case 'grain_gain':
                    data.grain_gain = float(row[cur_column])
                case 'gamma_blistering_slip':
                    data.gamma_blistering_slip = float(row[cur_column])
                case 'blistering_gain':
                    data.blistering_gain = float(row[cur_column])
                case 'cool_factor':
                    data.cool_factor = float(row[cur_column])
                case _:
                    pass
    return data

def write_tyre_data(data: TyreData, output_path: Path, cur_tyre_idx: int):
    try:
        writer = Writer(output_path / 'tyres.ini')
        strings = ['FRONT', 'REAR']
        if cur_tyre_idx == 0:
            for s in strings:
                writer.load()
                input_str = dedent(f"""
                [{s}]
                NAME={data.name}
                SHORT_NAME=ST
                WIDTH={data.width}
                RADIUS={data.radius_tyre}								
                RIM_RADIUS={data.radius_rim}							
                ANGULAR_INERTIA={data.inertia}							
                DAMP={data.damping_rate}									
                RATE={data.spring_rate_Nm}
                DY0=1.7698
                DY1=-0.040
                DX0=1.6438
                DX1=-0.040
                WEAR_CURVE={data.name}_{s.lower()}.lut		
                SPEED_SENSITIVITY={data.speed_sensitivity}
                RELAXATION_LENGTH={data.relaxation_length}	
                ROLLING_RESISTANCE_0={data.rolling_resistance}
                ROLLING_RESISTANCE_1={data.rr_velocity}
                ROLLING_RESISTANCE_SLIP={data.slip_angle}
                FLEX=0
                CAMBER_GAIN=1								; Camber gain value as slipangle multiplayer. default 1
                DCAMBER_0={data.dcamber_0}
                DCAMBER_1={data.dcamber_1}						
                FRICTION_LIMIT_ANGLE={data.friction_limit_angle}
                XMU=0.24
                PRESSURE_STATIC={data.cold_pressure}
                PRESSURE_SPRING_GAIN={data.pressure_increase_per_psi_Nm}
                PRESSURE_FLEX_GAIN={data.flex_increase_Nm}
                PRESSURE_RR_GAIN={data.rr_resistance_per_psi_Nm}
                PRESSURE_D_GAIN={data.loss_footprint_pressure_rise}
                PRESSURE_IDEAL={data.ideal_pressure}
                FZ0={data.fz0}
                LS_EXPY={data.ls_expy}
                LS_EXPX={data.ls_expx}
                DX_REF={data.dx_ref}		
                DY_REF={data.dy_ref}
                FLEX_GAIN={data.flex_gain}
                FALLOFF_LEVEL={data.falloff_level}
                FALLOFF_SPEED={data.falloff_speed}
                CX_MULT=1.0
                
                """)
                if s == 'FRONT':
                    writer.insert_after_section('COMPOUND_DEFAULT', input_str)
                else:
                    writer.insert_after_section('THERMAL_FRONT', input_str)
                writer.save()
                writer.load()
                input_thermal = dedent(f"""
                [THERMAL_{s}]
                SURFACE_TRANSFER={data.surface_transfer}
                PATCH_TRANSFER={data.patch_transfer}
                CORE_TRANSFER={data.core_transfer}
                INTERNAL_CORE_TRANSFER={data.internal_core_transfer}					
                FRICTION_K={data.friction_temp_K}			
                ROLLING_K={data.rolling_resistance_temp_K}
                SURFACE_ROLLING_K={data.surface_rolling_temp_K}
                PERFORMANCE_CURVE=tcurve_{data.name}.lut				
                GRAIN_GAMMA={data.gamma_curve_slip}				
                GRAIN_GAIN={data.grain_gain}
                BLISTER_GAMMA={data.gamma_blistering_slip}
                BLISTER_GAIN={data.blistering_gain}
                COOL_FACTOR={data.cool_factor}
                
                """)
                if s == 'FRONT':
                    writer.insert_after_section('FRONT', input_thermal)
                else:
                    writer.insert_after_section(f'REAR', input_thermal)
                writer.save()
        else:
            for s in strings:
                writer.load()
                input_str = dedent(f"""
                [{s}_{cur_tyre_idx}]
                NAME={data.name}
                SHORT_NAME=ST
                WIDTH={data.width}
                RADIUS={data.radius_tyre}								
                RIM_RADIUS={data.radius_rim}							
                ANGULAR_INERTIA={data.inertia}							
                DAMP={data.damping_rate}									
                RATE={data.spring_rate_Nm}
                DY0=1.7698
                DY1=-0.040
                DX0=1.6438
                DX1=-0.040
                WEAR_CURVE={data.name}_tyre.lut		
                SPEED_SENSITIVITY={data.speed_sensitivity}
                RELAXATION_LENGTH={data.relaxation_length}	
                ROLLING_RESISTANCE_0={data.rolling_resistance}
                ROLLING_RESISTANCE_1={data.rr_velocity}
                ROLLING_RESISTANCE_SLIP={data.slip_angle}
                FLEX=0
                CAMBER_GAIN=1								; Camber gain value as slipangle multiplayer. default 1
                DCAMBER_0={data.dcamber_0}
                DCAMBER_1={data.dcamber_1}						
                FRICTION_LIMIT_ANGLE={data.friction_limit_angle}
                XMU=0.24
                PRESSURE_STATIC={data.cold_pressure}
                PRESSURE_SPRING_GAIN={data.pressure_increase_per_psi_Nm}
                PRESSURE_FLEX_GAIN={data.flex_increase_Nm}
                PRESSURE_RR_GAIN={data.rr_resistance_per_psi_Nm}
                PRESSURE_D_GAIN={data.loss_footprint_pressure_rise}
                PRESSURE_IDEAL={data.ideal_pressure}
                FZ0={data.fz0}
                LS_EXPY={data.ls_expy}
                LS_EXPX={data.ls_expx}
                DX_REF={data.dx_ref}		
                DY_REF={data.dy_ref}
                FLEX_GAIN={data.flex_gain}
                FALLOFF_LEVEL={data.falloff_level}
                FALLOFF_SPEED={data.falloff_speed}
                CX_MULT=1.0
                
                """)
                if s == 'FRONT':
                    writer.insert_after_section(f'THERMAL_REAR_{cur_tyre_idx}', input_str)
                else:
                    writer.insert_after_section(f'THERMAL_FRONT_{cur_tyre_idx}', input_str)
                writer.save()
                writer.load()
                input_thermal = dedent(f"""
                [THERMAL_{s}_{cur_tyre_idx}]
                SURFACE_TRANSFER={data.surface_transfer}
                PATCH_TRANSFER={data.patch_transfer}
                CORE_TRANSFER={data.core_transfer}
                INTERNAL_CORE_TRANSFER={data.internal_core_transfer}					
                FRICTION_K={data.friction_temp_K}			
                ROLLING_K={data.rolling_resistance_temp_K}
                SURFACE_ROLLING_K={data.surface_rolling_temp_K}
                PERFORMANCE_CURVE=tcurve_{data.name}.lut				
                GRAIN_GAMMA={data.gamma_curve_slip}				
                GRAIN_GAIN={data.grain_gain}
                BLISTER_GAMMA={data.gamma_blistering_slip}
                BLISTER_GAIN={data.blistering_gain}
                COOL_FACTOR={data.cool_factor}
                
                """)
                if s == 'FRONT':
                    writer.insert_after_section(f'FRONT_{cur_tyre_idx}', input_thermal)
                else:
                    writer.insert_after_section(f'REAR_{cur_tyre_idx}', input_thermal)
                writer.save()
    except FileNotFoundError:
        print("tyres.ini does not exist and could not be written to")
    except Exception as ex:
        print(ex)
