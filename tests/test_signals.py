from src.signals import VehicleSpeed, BatteryState, GearState, Gear

def test_vehicle_speed():
    speed = VehicleSpeed(88.5)
    assert speed.value_kph == 88.5

def test_battery_soc():
    soc = BatteryState(75.0)
    assert soc.soc_percent == 75.0

def test_gear_enum():
    gear = GearState(Gear.DRIVE)
    assert gear.gear.value == "D"
