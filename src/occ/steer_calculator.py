import math
from typing import Any
import numpy as np


def normalize(v: np._ArrayT) -> np._ArrayT:
    """
    Normalizes the given vector.

    :param v: The vector to be normalized.
    :return: The normalized vector.
    """
    return v / np.linalg.norm(v)


def distance(a: np._ArrayT, b: np._ArrayT) -> np.floating[Any]:
    """
    Calculates the distance between two points.

    :param a: The first point.
    :param b: The second point.
    :return: The distance between the two points.
    """
    return np.linalg.norm(a - b)


def rotate_around_axis(point: np._ArrayT, axis_point: np._ArrayT, axis_dir: np._ArrayT, angle: float) -> np._ArrayT:
    """
    Mathematically rotates the given point around the given axis.

    :param point: The point to be rotated.
    :param axis_point: The axis to be rotated around.
    :param axis_dir: The direction of the rotation axis.
    :param angle: The angle of the rotation.
    :return: The rotated point.
    """
    p = point - axis_point
    k = normalize(axis_dir)
    p_rot = (p * math.cos(angle) +
             np.cross(k, p) * math.sin(angle) +
             k * np.dot(k, p) * (1 - math.cos(angle)))
    return axis_point + p_rot


def find_steering_angle(tyre_top: np._ArrayT, tyre_bottom: np._ArrayT, steer_tyre: np._ArrayT, steer_car: np._ArrayT, rack_move: float) -> float:
    """
    Calculates the best steering angle.

    :param tyre_top: The top point of the steering axis.
    :param tyre_bottom: The bottom point of the steering axis.
    :param steer_tyre: The coordinates of the point of the steering rod that is connected to the tyre.
    :param steer_car: The coordinates of the point of the steering rod that is connected to the car.
    :param rack_move: The degrees of movement
    :return: The best steering angle.
    """
    axis_dir = tyre_top - tyre_bottom
    axis_point = tyre_bottom
    original_length = distance(steer_tyre, steer_car)
    steer_car_new = steer_car + np.array([rack_move, 0.0, 0.0])
    best_angle = 0
    min_error = 1e9
    for angle in np.linspace(-0.1, 0.1, 2000):
        steer_tyre_rot = rotate_around_axis(steer_tyre, axis_point, axis_dir, angle)
        new_length = distance(steer_tyre_rot, steer_car_new)
        error = abs(new_length - original_length)
        if error < min_error:
            min_error = error
            best_angle = angle
    return best_angle


def compute_steer_ratio(tyre_top: np._ArrayT, tyre_bottom: np._ArrayT, steer_tyre: np._ArrayT, steer_car: np._ArrayT) -> float:
    """
    Calculates the linear steer rod ratio based on the suspension mounting points.

    :param tyre_top: The top point of the steering axis.
    :param tyre_bottom: The bottom point of the steering axis.
    :param steer_tyre: The coordinates of the point of the steering rod that is connected to the tyre.
    :param steer_car: The coordinates of the point of the steering rod that is connected to the car.
    :return: The linear steer rod ratio.
    """
    rack_move = 0.001
    a1 = find_steering_angle(tyre_top, tyre_bottom, steer_tyre, steer_car, rack_move)
    a2 = find_steering_angle(tyre_top, tyre_bottom, steer_tyre, steer_car, -rack_move)
    angle = (a1 - a2) / 2
    angle_deg = math.degrees(angle)
    ratio = rack_move / angle_deg # maybe correct, maybe not
    return ratio
