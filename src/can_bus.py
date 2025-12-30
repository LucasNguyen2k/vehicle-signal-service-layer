from src.message import CANMessage

class SimulatedCANBus:
    def __init__(self):
        self.listeners = []

    def subscribe(self, callback):
        self.listeners.append(callback)

    def send(self, message: CANMessage):
        for listener in self.listeners:
            listener(message)
