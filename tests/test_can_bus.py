from src.can_bus import SimulatedCANBus
from src.message import CANMessage

def test_can_bus_dispatches_messages():
    bus = SimulatedCANBus()
    received = []

    def listener(msg):
        received.append(msg)

    bus.subscribe(listener)

    msg = CANMessage(0x100, b'\x50')    # b'\x50' = 80 kmh in decimal

    bus.send(msg)

    assert received[0] == msg
