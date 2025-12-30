from src.signal_decoder import SignalDecoder
from src.message import CANMessage

def test_speed_signal_decoding():
    decoder = SignalDecoder()
    msg = CANMessage(arbitration_id=0x100, data=500)

    signal = decoder.decode(msg)

    assert signal.name == "vehicle.speed"
    assert signal.value == 50.0
    assert signal.unit == "km/h"

def test_unknown_can_id_returns_none():
    decoder = SignalDecoder()
    msg = CANMessage(arbitration_id=0x999, data=123)

    assert decoder.decode(msg) is None
