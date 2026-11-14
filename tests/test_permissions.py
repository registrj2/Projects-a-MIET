import pytest
from Smart_home import (
    Role, PermissionDeniedError, User,
    Light, Thermostat, Camera
)


# Добавление и удаление устройства

def test_admin_can_add_and_remove(admin):
    assert admin.can_add() is True
    assert admin.can_remove() is True


def test_resident_can_add_but_not_remove(resident):
    assert resident.can_add() is True
    assert resident.can_remove() is False


def test_guest_cannot_add_or_remove(guest):
    assert guest.can_add() is False
    assert guest.can_remove() is False


# Управление устройствами

def test_admin_controls_everything(admin, camera, thermostat, lamp):
    for device in (camera, thermostat, lamp):
        assert admin.can_control(device, "turn_on") is True
        assert admin.can_control(device, "start_record") is True

# Управление от имени жителя

def test_resident_controls_light_and_thermostat_but_not_camera(
        resident, lamp, thermostat, camera):
    assert resident.can_control(lamp, "set_brightness") is True
    assert resident.can_control(thermostat, "set_temperature") is True
    assert resident.can_control(camera, "start_record") is False

# Управление от имени гостя
def test_guest_only_switches_lights(guest, lamp, thermostat, camera):
    assert guest.can_control(lamp, "turn_on") is True
    assert guest.can_control(lamp, "turn_off") is True
    assert guest.can_control(lamp, "set_brightness") is False
    assert guest.can_control(thermostat, "turn_on") is False
    assert guest.can_control(camera, "turn_on") is False


# использование SmartHome

def test_guest_cannot_add_device(home, guest, lamp):
    with pytest.raises(PermissionDeniedError):
        home.append_device(guest, lamp)


def test_resident_cannot_remove_device(home, resident, lamp):
    home.append_device(resident, lamp)
    with pytest.raises(PermissionDeniedError):
        home.remove_device(resident, "L1")


def test_guest_cannot_change_temperature(home, admin, guest, thermostat):
    home.append_device(admin, thermostat)
    with pytest.raises(PermissionDeniedError):
        home.control_device(guest, "T1", "set_temperature", value=20)


def test_guest_cannot_control_camera(home, admin, guest, camera):
    home.append_device(admin, camera)
    with pytest.raises(PermissionDeniedError):
        home.control_device(guest, "C1", "turn_on")


def test_resident_cannot_control_camera(home, admin, resident, camera):
    home.append_device(admin, camera)
    with pytest.raises(PermissionDeniedError):
        home.control_device(resident, "C1", "stop_record")


def test_guest_can_toggle_lamp(home, admin, guest, lamp):
    home.append_device(admin, lamp)
    home.control_device(guest, "L1", "turn_on")
    assert lamp.power is True