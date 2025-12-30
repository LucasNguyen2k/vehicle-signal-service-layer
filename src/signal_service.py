import time
from src.signals import VehicleSignal

class SignalService:
    def __init__(self, state_processor):
        self.state_processor = state_processor

    def get_signal(self, signal_name: str) -> VehicleSignal | None:
        state = self.state_processor.get_state()

        if signal_name not in state:
            return None

        return VehicleSignal(
            name=signal_name,
            value=state[signal_name],
            unit=self._resolve_unit(signal_name),
            timestamp=time.time()
        )

    def _resolve_unit(self, signal_name: str) -> str:
        units = {
            "speed": "km/h",
            "rpm": "rpm",
            "engine_temp": "C"
        }
        return units.get(signal_name, "")
