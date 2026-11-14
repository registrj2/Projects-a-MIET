import pytest
from Smart_Home import Device, Light


def test_device_is_abstract():
    with pytest.raises(TypeError):
        Device("X", "X")


def test_device_subclass_without_methods_is_abstract():
    class Incomplete(Device):
        pass

    with pytest.raises(TypeError):
        Incomplete("I1", "Неполное устройство")


def test_device_id_and_name_saved(lamp):
    assert lamp.id == "L1"
    assert lamp.name == "Лампа в гостиной"


def test_device_default_power_is_off(lamp):
    assert lamp.power is False


def test_device_turn_on_and_off_changes_power(lamp):
    lamp.turn_on()
    assert lamp.power is True
    lamp.turn_off()
    assert lamp.power is False


def test_device_message_of_status_prints(lamp, capsys):
    lamp.turn_on()
    lamp.message_of_status()
    captured = capsys.readouterr()
    assert "включена" in captured.out