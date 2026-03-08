
class PartSuspensionData:
    def __init__(self):
        self.type: str = ''
        self.cog_wheel_distance_meter: float = 0.0
        self.track_width_meter: float = 0.0
        self.push_rod_length_meter: float = 0.0
        self.sprung_mass_kg: float = 0.0
        self.rim_offset_meter: float = 0.0
        # add type specific data here
        self.toe_out_meter: float = 0.0 # length of steering arm
        self.static_camber_degrees: float = 0.0
        self.spring_rate_Nm: float = 0.0 # wheel rate stiffness
        self.progressive_spring_rate_Nm: float = 0.0
        self.bump_stop_spring_rate_Nm: float = 0.0
        self.total_movement_range: float = 0.0
        self.damper_wheel_rate_stiffness_slow_compression: float = 0.0 # N sec/m
        self.damper_wheel_rate_stiffness_fast_compression: float = 0.0
        self.damper_wheel_rate_stiffness_slow_rebound: float = 0.0
        self.damper_wheel_rate_stiffness_fast_rebound: float = 0.0