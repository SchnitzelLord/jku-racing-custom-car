
class PartSuspensionData:
    type: str
    cog_wheel_distance_meter: float
    track_width_meter: float
    push_rod_length_meter: float
    sprung_mass_kg: float
    rim_offset_meter: float
    # add type specific data here
    toe_out_meter: float  # length of steering arm
    static_camber_degrees: float
    spring_rate_Nm: float  # wheel rate stiffness
    progressive_spring_rate_Nm: float
    bump_stop_spring_rate_Nm: float
    total_movement_range: float
    damper_wheel_rate_stiffness_slow_compression: float  # N sec/m
    damper_wheel_rate_stiffness_fast_compression: float
    damper_wheel_rate_stiffness_slow_rebound: float
    damper_wheel_rate_stiffness_fast_rebound: float