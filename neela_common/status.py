from enum import Enum


class RideStatus(str, Enum):
    REQUESTED = "requested"
    ASSIGNED = "assigned"
    PICKED_UP = "picked-up"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class DriverStatus(str, Enum):
    OFFLINE = "offline"
    ONLINE = "online"
    ON_TRIP = "on-trip"


TERMINAL = {RideStatus.COMPLETED, RideStatus.CANCELLED}
