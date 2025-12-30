class SignalValidator:
    @staticmethod
    def validate(signals):
        if not (0 <= signals.speed_kph <= 300):
            raise ValueError("Invalid speed")

        if signals.gear not in (-1, 0, 1, 2, 3, 4, 5, 6):
            raise ValueError("Invalid gear")

        if not (0 <= signals.battery_percent <= 100):
            raise ValueError("Invalid battery level")

        if not (-40 <= signals.motor_temp_c <= 150):
            raise ValueError("Invalid motor temperature")

        return True
