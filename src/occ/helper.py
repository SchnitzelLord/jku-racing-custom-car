from enum import Enum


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