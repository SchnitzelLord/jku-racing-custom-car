import math
import numpy as np


def normalize(v):
    """
    Normalizes the given vector.

    :param v: The vector to be normalized.
    :type v: Numpy array.
    :return: The normalized vector.
    :rtype: Numpy array.
    """
    return v / np.linalg.norm(v)


def distance(a, b):
    """
    Calculates the distance between two points.

    :param a: The first point.
    :type a: Numpy array.
    :param b: The second point.
    :type b: Numpy array.
    :return: The distance between the two points.
    :rtype: Numpy array.
    """
    return math.sqrt(math.pow(a[0] - b[0],2) + math.pow(a[1] - b[1],2) + math.pow(a[2] - b[2],2))


def rotate_around_axis(point, axis_point, axis_dir, angle: float):
    """
    Mathematically rotates the given point around the given axis using Rodrigues' rotation formula.

    :param point: The point to be rotated.
    :type point: Numpy array.
    :param axis_point: The axis to be rotated around.
    :type axis_point: Numpy array.
    :param axis_dir: The direction of the rotation axis.
    :type axis_dir: Numpy array.
    :param angle: The angle of the rotation.
    :return: The rotated point.
    :rtype: Numpy array.
    """
    p = point - axis_point
    k = normalize(axis_dir)
    p_rot = (p * math.cos(angle) + np.cross(k, p) * math.sin(angle) + k * np.dot(k, p) * (1 - math.cos(angle)))
    return axis_point + p_rot


def find_steering_angle(tyre_top, tyre_bottom, steer_tyre, steer_car, rack_move) -> float:
    """
    Calculates the best steering angle using Rodrigues' rotation formula.

    :param tyre_top: The top point of the steering axis.
    :type tyre_top: Numpy array.
    :param tyre_bottom: The bottom point of the steering axis.
    :type tyre_bottom: Numpy array.
    :param steer_tyre: The coordinates of the point of the steering rod that is connected to the tyre.
    :type steer_tyre: Numpy array.
    :param steer_car: The coordinates of the point of the steering rod that is connected to the car.
    :type steer_car: Numpy array.
    :param rack_move: The degrees of movement
    :type rack_move: Numpy array.
    :return: The best steering angle.
    """
    axis_dir = normalize(tyre_top - tyre_bottom)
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


def compute_steer_ratio(tyre_top, tyre_bottom, steer_tyre, steer_car) -> float:
    """
    Calculates the linear steer rod ratio based on the suspension mounting points.

    :param tyre_top: The top point of the steering axis.
    :type tyre_top: Numpy array.
    :param tyre_bottom: The bottom point of the steering axis.
    :type tyre_bottom: Numpy array.
    :param steer_tyre: The coordinates of the point of the steering rod that is connected to the tyre.
    :type steer_tyre: Numpy array.
    :param steer_car: The coordinates of the point of the steering rod that is connected to the car.
    :type steer_car: Numpy array.
    :return: The linear steer rod ratio.
    """
    rack_move = 0.001
    a1 = find_steering_angle(tyre_top, tyre_bottom, steer_tyre, steer_car, rack_move)
    a2 = find_steering_angle(tyre_top, tyre_bottom, steer_tyre, steer_car, -rack_move)
    angle = (a1 - a2) / 2
    angle_deg = math.degrees(angle)
    ratio = rack_move / angle_deg
    return ratio
