
class OccWingData:
    """
    Stores the positions of the three wings of the car after being selected in the GUI.
    """
    def __init__(self):
        """
        Creates a new OccWingData object.
        """
        self.front_wing: list[float] = []
        self.body_wing: list[float] = []
        self.rear_wing: list[float] = []

    def set_values(self, origin: list[float]):
        try:
            self.front_wing[0] = round((self.front_wing[0] - origin[0]) / 1000, 3)
            self.front_wing[1] = round((self.front_wing[1]- origin[1]) / 1000, 3)
            self.front_wing[2] = round((self.front_wing[2] - origin[2]) / 1000, 3)
            self.rear_wing[0] = round((self.rear_wing[0] - origin[0]) / 1000, 3)
            self.rear_wing[1] = round((self.rear_wing[1] - origin[1]) / 1000, 3)
            self.rear_wing[2] = round((self.rear_wing[2] - origin[2]) / 1000, 3)
            self.body_wing[0] = round((self.body_wing[0] - origin[0]) / 1000, 3)
            self.body_wing[1] = round((self.body_wing[1] - origin[1]) / 1000, 3)
            self.body_wing[2] = round((self.body_wing[2] - origin[2]) / 1000, 3)
        except IndexError:
            print("Not all wing positions were set.")
