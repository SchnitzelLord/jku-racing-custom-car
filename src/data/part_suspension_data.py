
class PartSuspensionData:
    """
    A data class that stores all of the necessary data for one part of the suspensions (i.e. Front, Rear or Heave Front).
    """
    def __init__(self):
        """
        Creates a new PartSuspensionData object.
        """
        self.type: str = ''
        self.cg_wheel_distance_meter: float = 0.0
        self.push_rod_length_meter: float = 0.0
        self.unsprung_mass_kg: float = 0.0
        self.rim_offset_meter: float = 0.0
        self.toe_out: float = 0.0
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
