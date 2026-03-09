import csv

class TyreData:
    def __init__(self):
        self.name: str = ''
        self.width: float = 0.0
        self.radius_rim: float = 0.0 #add 1 inch = 2.54 cm
        self.inertia: float = 0.0 # rim + tire + brake disc
        self.damping_rate: float = 0.0 # N sec/m
        self.spring_rate_Nm: float = 0.0
        self.speed_sensitivity: float = 0.0
        self.relaxation_length: float = 0.0
        self.rolling_resistance: float = 0.0
        self.rr_velocity: float = 0.0 # rolling resistance velocity squared
        self.slip_angle: float = 0.0
        self.tire_flex: float = 0.0
        self.dcamber: float = 0.0 # ? D=D*(1.0 - (camberRAD*DCAMBER_0 + camberRAD^2 * DCAMBER_1)) , camberRAD=absolute value of camber in radians
        self.friction_limit_angle: float = 0.0
        self.cold_pressure: float = 0.0
        self.pressure_increase_per_psi_Nm: float = 0.0
        self.flex_increase_Nm: float = 0.0
        self.rr_resistance_per_psi_Nm: float = 0.0
        self.loss_footprint_pressure_rise: float = 0.0
        self.ideal_pressure: float = 0.0
        self.fz0: float = 0.0 # average weight load of front/back tires
        self.ls_expx: float = 0.0
        self.ls_expy: float = 0.0
        self.dx_ref: float = 0.0
        self.dy_ref: float = 0.0
        self.flex_gain: float = 0.0
        self.falloff_level: float = 0.0
        self.falloff_speed: float = 0.0
        self.surface_transfer: float = 0.0
        self.patch_transfer: float = 0.0
        self.core_transfer: float = 0.0
        self.internal_core_transfer: float = 0.0
        self.friction_temp_K: float = 0.0
        self.rolling_resistance_temp_K: float = 0.0
        self.gamma_curve_slip: float = 0.0
        self.grain_gain: float = 0.0 # slipangle * (1+gain%)
        self.gamma_blistering_slip: float = 0.0
        self.blistering_gain: float = 0.0
        self.surface_rr_temp_K: float = 0.0


def parse_tyre_data(filename: str) -> TyreData: # doesn't read all data yet
    data = TyreData()
    with open(filename) as csvfile:
        reader = csv.reader(csvfile)
        next(reader)
        for row in reader:
            match row[0]:
                case 'name':
                    data.name = row[1]
                case 'width':
                    data.width = float(row[1])
                case 'radius_rim':
                    data.radius_rim = float(row[1])
                case 'inertia':
                    data.inertia = float(row[1])
                case 'damping_rate':
                    data.damping_rate = float(row[1])
                case 'spring_rate':
                    data.spring_rate_Nm = float(row[1])
                case 'speed_sensitivity':
                    data.speed_sensitivity = float(row[1])
                case 'relaxation_length':
                    data.relaxation_length = float(row[1])
                case 'rolling_resistance':
                    data.rolling_resistance = float(row[1])
                case 'rr_velocity':
                    data.rr_velocity = float(row[1])
                case 'slip_angle':
                    data.slip_angle = float(row[1])
                case 'tire_flex':
                    data.tire_flex = float(row[1])
                case 'dcamber':
                    data.dcamber = float(row[1])
                case 'friction_limit_angle':
                    data.friction_limit_angle = float(row[1])
                case 'cold_pressure':
                    data.cold_pressure = float(row[1])
                case 'pressure_increase_per_psi':
                    data.pressure_increase_per_psi_Nm = float(row[1])
                case 'flex_increase_per_psi':
                    data.flex_increase_Nm = float(row[1])
                case 'rr_resistance_per_psi':
                    data.rer_resistance_per_psi_Nm = float(row[1])
                case 'loss_footprint_pressure_rise':
                    data.loss_footprint_pressure_rise = float(row[1])
                case 'ideal_pressure':
                    data.ideal_pressure = float(row[1])
                case 'flex_gain':
                    data.flex_gain = float(row[1])
                case 'falloff_level':
                    data.falloff_level = float(row[1])
                case 'falloff_speed':
                    data.falloff_speed = float(row[1])
                case 'surface_transfer':
                    data.surface_transfer = float(row[1])
                case 'patch_transfer':
                    data.patch_transfer = float(row[1])
                case 'core_transfer':
                    data.core_transfer = float(row[1])
                case 'internal_core_transfer':
                    data.internal_core_transfer = float(row[1])
                case 'friction_temp':
                    data.friction_temp_K = float(row[1])
                case 'rolling_resistance_temp':
                    data.rolling_resistance_temp_K = float(row[1])
                case 'gamma_curve_slip':
                    data.gamma_curve_slip = float(row[1])
                case 'grain_gain':
                    data.grain_gain = float(row[1])
                case 'gamma_blistering_slip':
                    data.gamma_blistering_slip = float(row[1])
                case 'blistering_gain':
                    data.blistering_gain = float(row[1])
                case 'surface_rr_temp':
                    data.surface_rr_temp_K = float(row[1])
                case _:
                    pass
    return data

def write_tyre_data(data: TyreData, output_path: str):
    pass