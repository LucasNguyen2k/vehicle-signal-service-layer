import pytest
from src.signals import VehiclePrimeSignals
from src.processor import VehicleStateProcessor
from src.processor import CANProcessor
from src.message import CANMessage

def test_valid_signal_update():
    processor = VehicleStateProcessor()
    signals = VehiclePrimeSignals(80, 3, 70, 60)

    state = processor.update(signals)
    assert state["speed"] == 80
    assert state["gear"] == 3

def test_invalid_speed_rejected():
    processor = VehicleStateProcessor()
    signals = VehiclePrimeSignals(400, 3, 70, 60)

    with pytest.raises(ValueError):
        processor.update(signals)

def test_overspeed_event_triggered():
    processor = CANProcessor()

    msg = CANMessage(
        arbitration_id=0x100,
        data=bytes([130])
    )

    processor.handle(msg)

    assert len(processor.events) == 1
    assert "OVERSPEED" in processor.events[0]
