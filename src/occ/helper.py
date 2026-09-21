import math
from enum import Enum
from itertools import combinations

import numpy as np
from OCC.Core.gp import gp_Pnt


class SelectState(Enum):
    NONE = 0
    FRONT_HUB = 1
    FRONT_ROD = 2
    REAR_HUB = 3
    REAR_ROD = 4
    FRONT_WING = 5
    BODY_WING = 6
    REAR_WING = 7
    TRACK = 8


class WingState(Enum):
    FRONT = 0
    BODY = 1
    REAR = 2

class SuspState(Enum):
    FRONT = 0
    REAR = 1

class LastPressed(Enum):
    NONE = 0
    FRONT_DWB = 1
    REAR_DWB = 2
    FRONT_STRUT = 3
    REAR_STRUT = 4
    TRACK = 5
    FRONT_WING = 6
    BODY_WING = 7
    REAR_WING = 8


def get_points(vertices: list[list[float]], hub_point: list[float]) -> list[list[float]]:
    """
    Calculates the needed connection points for the suspension based off the selected shape in the GUI.
    It takes the closest and farthest points as the two attachment points and divides their coordinates by 1000 to go from *mm* to *m*.

    :param vertices: The selected shape represented as a list of vertices. Each vertex is again a list of coordinates.
    :param hub_point: The wheel hub center point which is used as reference.
    :return: A list of the closest and farthest vertices in relation to the hub point, that will be used for the suspension. The first element is the closest and the second element is the farthest.
    """
    min_point: list[float] = []
    min_distance: float = 1000000000
    max_point: list[float] = []
    max_distance: float = 0
    for vertex in vertices:
        cur_vector = [vertex[0] - hub_point[0], vertex[1] - hub_point[1], vertex[2] - hub_point[2]]
        cur_distance = math.sqrt(
            math.pow(cur_vector[0], 2) + math.pow(cur_vector[1], 2) + math.pow(cur_vector[2], 2))
        if cur_distance < min_distance:
            min_distance = cur_distance
            min_point = list(vertex)
        if cur_distance > max_distance:
            max_distance = cur_distance
            max_point = list(vertex)
    min_point[0] = min_point[0] / 1000  # needs to be inverted, since ac expects x to be in the opposite direction
    min_point[1] = min_point[1] / 1000
    min_point[2] = min_point[2] / 1000
    max_point[0] = max_point[0] / 1000
    max_point[1] = max_point[1] / 1000
    max_point[2] = max_point[2] / 1000
    point_list = [min_point, max_point]
    return point_list


def get_center_point(vertices: list[list[float]]) -> gp_Pnt:
    """
    Calculates the center point of the selected shape in the GUI.
    For ease of use and implementation, it averages out the the x, y and z coordinates of all vertices of the shape.

    :param vertices: The selected shape represented as a list of vertices. Each vertex is again a list of coordinates.
    :return: The center point of the given shape.
    """
    total_x = 0
    total_y = 0
    total_z = 0
    length = len(vertices)
    for vertex in vertices:
        total_x += vertex[0]
        total_y += vertex[1]
        total_z += vertex[2]
    return gp_Pnt(total_x / length, total_y / length, total_z / length)


def get_distance(point1: list[float], point2: list[float]) -> float:
    """
    Calculates the distance between two points.

    :param point1: The first point
    :param point2: The second point
    :return: The absolute distance between the two points.
    """
    distance = math.sqrt(
        math.pow(point1[0] - point2[0], 2) + math.pow(point1[1] - point2[1], 2) + math.pow(point1[2] - point2[2], 2))
    return round(distance / 1000, 2)


def get_length(vertices: list[list[float]]) -> float:
    """
    Gets the length of a shape by calculating the maximum distance between two points.

    :param vertices: The shape represented as a list of vertices. Each vertex is again a list of coordinates.
    :return: The length of the given shape.
    """
    max_dist = -1
    for a, b in combinations(vertices, 2):
        dist = math.dist(a, b)
        if dist > max_dist:
            max_dist = dist
    return round(max_dist / 1000, 2)


def calculate_camber(vertices: list[list[float]], center: list[float]) -> float: #bad
    """
    Calculates the static camber of a wheel based on its vertices.

    :param vertices: The wheel given as a list of vertices. Each vertex is again a list of coordinates.
    :param center: The center point of the wheel.
    :return: The static camber of the wheel in relation to the y-axis, given in degrees.
    """
    for vertex in vertices:
        vertex[0] -= center[0]
        vertex[1] -= center[1]
        vertex[2] -= center[2]
    vertex_array = np.array(vertices)
    convolution = np.cov(vertex_array.T)
    eigenvalues, eigenvectors = np.linalg.eigh(convolution)
    wheel_axis = eigenvectors[:, np.argmax(eigenvalues)]
    if wheel_axis[1] < 0:
        wheel_axis = -wheel_axis
    degrees = math.acos((wheel_axis[1]) / math.sqrt(
        math.pow(wheel_axis[0], 2) + math.pow(wheel_axis[1], 2) + math.pow(wheel_axis[2], 2)))
    degrees = -math.degrees(degrees)
    return round(degrees, 2)