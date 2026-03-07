import csv

class TyreData:
    name: str
    width: float
    radius_rim: float #add 1 inch = 2.54 cm
    inertia: float # rim + tire + brake disc
    damping_rate: float # N sec/m
    spring_rate_Nm: float
    speed_sensitivity: float
    relaxation_length: float
    rolling_resistance: float
    rr_velocity: float # rolling resistance velocity squared
    slip_angle: float
    tire_flex: float
    dcamber: float # ? D=D*(1.0 - (camberRAD*DCAMBER_0 + camberRAD^2 * DCAMBER_1)) , camberRAD=absolute value of camber in radians
    friction_limit_angle: float
    cold_pressure: float
    pressure_increase_per_psi_Nm: float
    flex_increase_Nm: float
    rr_resistance_per_psi_Nm: float
    loss_footprint_pressure_rise: float
    ideal_pressure: float
    fz0: float # average weight load of front/back tires
    ls_expx: float
    ls_expy: float
    dx_ref: float
    dy_ref: float
    flex_gain: float
    falloff_level: float
    falloff_speed: float
    surface_transfer: float
    patch_transfer: float
    core_transfer: float
    internal_core_transfer: float
    friction_temp_K: float
    rolling_resistance_temp_K: float
    gamma_curve_slip: float
    grain_gain: float # slipangle * (1+gain%)
    gamma_blistering_slip: float
    blistering_gain: float
    surface_rr_temp_K: float


def parse_tyre_data(filename: str) -> TyreData:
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

def write_tyre_data():
    pass