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
    velocity: float # rolling resistance squared
    slip_angle: float
    tire_flex: float
    dcamber: float # ? D=D*(1.0 - (camberRAD*DCAMBER_0 + camberRAD^2 * DCAMBER_1)) , camberRAD=absolute value of camber in radians
    friction_limit_angle: float
    cold_pressure: float
    increase_per_psi_Nm: float
    increase_flex_Nm: float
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


def parse_tyre_data(reader: csv.DictReader, cur_tyre_idx: int) -> TyreData:
    data = TyreData()
    for row in reader:
        if cur_tyre_idx > 0:
            pass
        match row[0]:
            case 'name':
                pass #help idk how to do this


def write_tyre_data():
    pass