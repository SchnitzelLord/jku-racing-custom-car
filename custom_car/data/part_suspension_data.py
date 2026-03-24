
class PartSuspensionData:
    def __init__(self):
        self.type: str = ''
        self.cg_wheel_distance_meter: float = 0.0
        self.track_width_meter: float = 0.0
        self.push_rod_length_meter: float = 0.0
        self.sprung_mass_kg: float = 0.0
        self.rim_offset_meter: float = 0.0
        # WB specific data
        self.WB_top_front: list[float] = []
        self.WB_top_rear: list[float] = []

        self.WB_bottom_front: list[float] = []
        self.WB_bottom_rear: list[float] = []
        # WB specific data
        self.WB_tyre_top: list[float] = []

        self.WB_tyre_bottom: list[float] = []
        self.WB_steer: list[float] = []
        self.WB_tyre_steer: list[float] = []
        # STRUT specific data
        self.STRUT_car: list[float] = []
        self.STRUT_tyre: list[float] = []

        self.toe_out_meter: float = 0.0 # length of steering arm
        self.static_camber_degrees: float = 0.0
        self.spring_rate_Nm: float = 0.0 # wheel rate stiffness
        self.progressive_spring_rate_Nm: float = 1.0
        self.bump_stop_spring_rate_Nm: float = 0.0
        self.bump_stop_up_distance: float = 0.0
        self.bump_stop_down_distance: float = 0.0
        self.total_movement_range: float = 0.0
        self.damper_wheel_rate_stiffness_slow_compression: float = 0.0 # N sec/m
        self.damper_wheel_rate_stiffness_fast_compression: float = 0.0
        self.damper_wheel_threshold: float = 0.0
        self.damper_wheel_rate_stiffness_slow_rebound: float = 0.0
        self.damper_wheel_rate_stiffness_fast_rebound: float = 0.0
        self.damper_wheel_rebound_threshold: float = 0.0

    def check_DWB(self) -> bool:
        if self.type == 'DWB':
            return True
        return False

    def check_STRUT(self) -> bool:
        if self.type == 'STRUT':
            return True
        return False