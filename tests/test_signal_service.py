from src.signal_service import SignalService

class FakeProcessor:
    def get_state(self):
        return {
            "speed": 80,
            "rpm": 3000
        }

def test_get_vehicle_signal():
    service = SignalService(FakeProcessor())

    signal = service.get_signal("speed")

    assert signal.name == "speed"
    assert signal.value == 80
    assert signal.unit == "km/h"
