from dataclasses import dataclass
from enum import Enum

class Gear(Enum):
    PARK = "P"
    DRIVE = "D"
    REVERSE = "R"
    NEUTRAL = "N"

@dataclass
class VehicleSpeed:
    value_kph: float

@dataclass
class BatteryState:
    soc_percent: float  # State of Charge

@dataclass
class GearState:
    gear: Gear

@dataclass
class VehiclePrimeSignals:
    speed_kph: float
    gear: int
    battery_percent: float
    motor_temp_c: float

@dataclass
class VehicleSignal:                # VSS-style signals
    name: str
    value: float | int | bool
    unit: str
    timestamp: float
