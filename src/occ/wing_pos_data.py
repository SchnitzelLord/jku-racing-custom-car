import statistics as stat

class OccWingData:
    """
    Stores the positions of the three wings of the car after being selected in the GUI.
    """
    def __init__(self):
        """
        Creates a new OccWingData object.
        """
        self.point_list: list[list[float]] = [] # frontleft, frontright, bodyleft, bodyright, rear
        self.front_wing: list[float] = [0,0,0]
        self.body_wing: list[float] = [0,0,0]
        self.rear_wing: list[float] = [0,0,0]

    def set_values(self, origin: list[float]): # replace with point data structure that has id of point
        try:
            for entry in self.point_list:
                entry[0] -= origin[0]
                entry[1] -= origin[1]
                entry[2] -= origin[2]
            front = [(self.point_list[0][0] + self.point_list[1][0]) / 2, (self.point_list[0][1] + self.point_list[1][1]) / 2, (self.point_list[0][2] + self.point_list[1][2]) / 2]
            body = [(self.point_list[2][0] + self.point_list[3][0]) / 2, (self.point_list[2][1] + self.point_list[3][1]) / 2, (self.point_list[2][2] + self.point_list[3][2]) / 2]
            self.front_wing[0] = round(front[0] / 1000, 3)
            self.front_wing[1] = round(front[1] / 1000, 3)
            self.front_wing[2] = round(front[2] / 1000, 3)
            self.body_wing[0] = round(body[0] / 1000, 3)
            self.body_wing[1] = round(body[1] / 1000, 3)
            self.body_wing[2] = round(body[2] / 1000, 3)
            self.rear_wing[0] = round(self.point_list[4][0] / 1000, 3)
            self.rear_wing[1] = round(self.point_list[4][1] / 1000, 3)
            self.rear_wing[2] = round(self.point_list[4][2] / 1000, 3)
        except IndexError:
            print("Not all wing positions were set.")
