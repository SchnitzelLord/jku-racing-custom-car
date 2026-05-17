from src.occ.steer_calculator import compute_steer_ratio
import numpy as np


class OccSusData:
    """
    A data class that stores all of the suspension data gained through selection in the GUI.
    """
    def __init__(self):
        """
        Creates a new OccData object.
        """
        self.isDWB = False
        self.point_list: list[list[float]] = []
        self.WB_top_front: list[float] = [0.0, 0.0, 0.0]
        self.WB_top_rear: list[float] = [0.0, 0.0, 0.0]
        self.STRUT_car: list[float] = [0.0, 0.0, 0.0]
        self.STRUT_tyre: list[float] = [0.0, 0.0, 0.0]
        self.WB_bottom_front: list[float] = [0.0, 0.0, 0.0]
        self.WB_bottom_rear: list[float] = [0.0, 0.0, 0.0]
        self.WB_tyre_top: list[float] = [0.0, 0.0, 0.0]
        self.WB_tyre_bottom: list[float] = [0.0, 0.0, 0.0]
        self.WB_steer: list[float] = [0.0, 0.0, 0.0]
        self.WB_tyre_steer: list[float] = [0.0, 0.0, 0.0]
        self.linear_steer_ratio: float = 0.0
        self.wheelbase: float = 0.0
        self.track_width: float = 0.0
        self.toe_out: float = 0.0
        self.static_camber: float = 0.0

    def add_point(self, x: float, y: float, z: float):
        """
        Adds a point to the internal list of selected points.

        :param x: X-coordinate of the point.
        :param y: Y-coordinate of the point.
        :param z: Z-coordinate of the point.
        """
        self.point_list.append([x, y, z])

    def set_values(self, side: str):
        """
        Takes the points saved in the internal point list and assigns them to the correct variables.
        The points are assumed to be selected and added in the correct order.

        :param side: Can be "front" or "rear", depending on which side of the suspension was selected.
        """

        try:
            x_zero = self.point_list[0][0] / 1000
            y_zero = self.point_list[0][1] / 1000
            z_zero = self.point_list[0][2] / 1000
            for entry in self.point_list:
                entry[0] -= x_zero
                entry[0] = round(entry[0], 3)
                entry[1] -= y_zero
                entry[1] = round(entry[1], 3)
                entry[2] -= z_zero
                entry[2] = round(entry[2], 3)
            if self.isDWB:
                self.WB_tyre_top = [-self.point_list[1][0], self.point_list[1][1], self.point_list[1][2]]
                self.WB_top_front = [-self.point_list[2][0], self.point_list[2][1], self.point_list[2][2]]
                self.WB_top_rear = [-self.point_list[4][0], self.point_list[4][1], self.point_list[4][2]]
                self.WB_tyre_bottom = [-self.point_list[5][0], self.point_list[5][1], self.point_list[5][2]]
                self.WB_bottom_front = [-self.point_list[6][0], self.point_list[6][1], self.point_list[6][2]]
                self.WB_bottom_rear = [-self.point_list[8][0], self.point_list[8][1], self.point_list[8][2]]
                #self.WB_tyre_steer = [-self.point_list[9][0], self.point_list[9][1], self.point_list[9][2]]
                #self.WB_steer = [-self.point_list[10][0], self.point_list[10][1], self.point_list[10][2]]
                self.WB_tyre_steer = [0.112, -0.078, -0.063]
                self.WB_steer = [0.371, -0.047, -0.1399]
                self.linear_steer_ratio = compute_steer_ratio(np.array(self.WB_tyre_top), np.array(self.WB_tyre_bottom), np.array(self.WB_tyre_steer), np.array(self.WB_steer))
            else:
                self.STRUT_tyre = [-self.point_list[1][0], self.point_list[1][1], self.point_list[1][2]]
                self.STRUT_car = [-self.point_list[2][0], self.point_list[2][1], self.point_list[2][2]]
                self.WB_tyre_bottom = [-self.point_list[3][0], self.point_list[3][1], self.point_list[3][2]]
                self.WB_bottom_front = [-self.point_list[4][0], self.point_list[4][1], self.point_list[4][2]]
                self.WB_bottom_rear = [-self.point_list[6][0], self.point_list[6][1], self.point_list[6][2]]
                #self.WB_tyre_steer = [-self.point_list[7][0], self.point_list[7][1], self.point_list[7][2]]
                #self.WB_steer = [-self.point_list[8][0], self.point_list[8][1], self.point_list[8][2]]
                self.WB_tyre_steer = [0.096, 0.002, 0.085]
                self.WB_steer = [0.367, 0.022, 0.105]
                self.linear_steer_ratio = compute_steer_ratio(np.array(self.STRUT_tyre), np.array(self.WB_tyre_bottom), np.array(self.WB_tyre_steer), np.array(self.WB_steer))

        except IndexError:
            print(f"Missing data: {side}")


