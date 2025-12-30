from src.message import CANMessage
from src.signals import VehicleSignal
import time

class SignalDecoder:
    SIGNAL_MAP = {
        0x100: ("vehicle.speed", "km/h", lambda d: d * 0.1),
        0x101: ("engine.rpm", "rpm", lambda d: d * 10),
    }

    def decode(self, message: CANMessage) -> VehicleSignal | None:
        if message.arbitration_id not in self.SIGNAL_MAP:
            return None

        name, unit, transform = self.SIGNAL_MAP[message.arbitration_id]
        value = transform(message.data)

        return VehicleSignal(name=name, value=value, unit=unit, timestamp=time.time())
