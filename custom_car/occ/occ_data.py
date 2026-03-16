
class OccData:
    def __init__(self):
        self.isDWB = False
        self.point_list: list[list[float]] = []
        self.WB_top_front: list[float] = []
        self.WB_top_rear: list[float] = []
        self.STRUT_car: list[float] = []
        self.STRUT_tyre: list[float] = []
        self.WB_bottom_front: list[float] = []
        self.WB_bottom_rear: list[float] = []
        self.WB_tyre_top: list[float] = []
        self.WB_tyre_bottom: list[float] = []
        self.WB_steer: list[float] = []
        self.WB_tyre_steer: list[float] = []


    def add_point(self, x: float, y: float, z: float):
        self.point_list.append([x, y, z])

    def set_values(self): # TODO: change points order
        x_zero = self.point_list[0][0]
        y_zero = self.point_list[0][1]
        z_zero = self.point_list[0][2]
        for entry in self.point_list:
            entry[0] -= x_zero
            entry[1] -= y_zero
            entry[2] -= z_zero
        if self.isDWB:
            self.WB_top_front = self.point_list[1]
            self.WB_top_rear = self.point_list[2]
            self.WB_bottom_front = self.point_list[3]
            self.WB_bottom_rear = self.point_list[4]
            self.WB_tyre_top = self.point_list[5]
            self.WB_tyre_bottom = self.point_list[6]
            self.WB_steer = self.point_list[7]
            self.WB_tyre_steer = self.point_list[8]
        else:
            self.STRUT_car = self.point_list[1]
            self.STRUT_tyre = self.point_list[2]
            self.WB_bottom_front = self.point_list[3]
            self.WB_bottom_rear = self.point_list[4]
            self.WB_tyre_bottom = self.point_list[5]
            self.WB_steer = self.point_list[6]
            self.WB_tyre_steer = self.point_list[7]




