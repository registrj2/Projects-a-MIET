import pytest
from Smart_Home import SmartHome, Light, PermissionDeniedError



# проверка пустых значений
def test_home_initially_empty(home):
    assert home.devices == []

# проверка кол-во устройств в доме
def test_home_init_with_devices(lamp, thermostat):
    home = SmartHome([lamp, thermostat])
    assert len(home.devices) == 2


def test_home_devices_returns_copy(home, admin, lamp):
    home.append_device(admin, lamp)
    snapshot = home.devices
    snapshot.append("мусор")
    assert len(home.devices) == 1


def test_home_add_device(home, admin, lamp):
    home.append_device(admin, lamp)
    assert home.find_device("L1") is lamp


def test_home_add_duplicate_id_raises(home, admin, lamp, thermostat):
    home.append_device(admin, lamp)
    other = Light("L1", "Другая лампа")
    with pytest.raises(ValueError):
        home.append_device(admin, other)


def test_home_remove_device(home, admin, lamp):
    home.append_device(admin, lamp)
    home.remove_device(admin, "L1")
    assert home.find_device("L1") is None


def test_home_remove_missing_raises(home, admin):
    with pytest.raises(KeyError):
        home.remove_device(admin, "None")


def test_home_find_device_missing_returns_none(home):
    assert home.find_device("unknown") is None


def test_home_control_device_unknown_raises(home, admin):
    with pytest.raises(KeyError):
        home.control_device(admin, "unknown", "turn_on")


def test_home_control_device_unknown_command_raises(home, admin, lamp):
    home.append_device(admin, lamp)
    with pytest.raises(AttributeError):
        home.control_device(admin, "L1", "self_destruct")


def test_home_control_device_private_command_raises(home, admin, lamp):
    home.append_device(admin, lamp)
    with pytest.raises(AttributeError):
        home.control_device(admin, "L1", "_power")


def test_home_control_device_success(home, admin, lamp):
    home.append_device(admin, lamp)
    home.control_device(admin, "L1", "turn_on")
    assert lamp.power is True


def test_home_control_with_kwargs(home, resident, lamp):
    home.append_device(resident, lamp)
    home.control_device(resident, "L1", "set_brightness", value = 60)
    assert lamp.light == 60