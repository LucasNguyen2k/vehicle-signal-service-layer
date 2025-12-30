from src.validator import SignalValidator
from src.message import CANMessage

class VehicleStateProcessor:
    def __init__(self):
        self.state = {}

    def update(self, signals):
        SignalValidator.validate(signals)

        self.state = {
            "speed": signals.speed_kph,
            "gear": signals.gear,
            "battery": signals.battery_percent,
            "motor_temp": signals.motor_temp_c
        }

        return self.state

class CANProcessor:
    def __init__(self):
        self.events = []

    def handle(self, message: CANMessage):
        if message.arbitration_id == 0x100:
            speed = message.data[0]
            if speed > 120:
                self.events.append(
                    f"OVERSPEED detected: {speed} km/h"
                )
