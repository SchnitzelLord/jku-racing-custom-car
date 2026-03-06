from part_suspension_data import PartSuspensionData

class SuspensionData:
    wheelbase_meter: float
    front_weight_distribution_percentage: float
    ARB_stiffness_front_Nm: float
    ARB_stiffness_back_Nm: float
    front_suspension: PartSuspensionData
    back_suspension: PartSuspensionData
    heaveFront: PartSuspensionData

def parse_suspension_data(filename: str) -> SuspensionData:
    pass

def write_suspension_data():
    pass