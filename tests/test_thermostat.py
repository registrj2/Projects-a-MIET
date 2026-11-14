import pytest
from Smart_Home import Thermostat


def test_thermostat_temp_init(thermostat):
    assert thermostat.temp == 24


def test_thermostat_temp_change(thermostat):
    thermostat.temp = -100
    assert thermostat.temp == -100

    thermostat.temp = -20
    assert thermostat.temp == -20

    thermostat.temp = 20
    assert thermostat.temp == 20


@pytest.mark.parametrize("bad_value", [-50, -100, 50, -24])
def test_thermostat_target_out_of_range(thermostat, bad_value):
    with pytest.raises(ValueError):
        thermostat.target = bad_value


@pytest.mark.parametrize("good_value", [5, 20, 35])
def test_thermostat_target_valid(thermostat, good_value):
    thermostat.target = good_value
    assert thermostat.target == good_value


def test_thermostat_turn_on_off(thermostat):
    thermostat.turn_on()
    assert thermostat.power is True
    thermostat.turn_off()
    assert thermostat.power is False


def test_thermostat_message_of_status(thermostat, capsys):
    thermostat.turn_on()
    thermostat.message_of_status()
    out = capsys.readouterr().out
    assert "включен" in out
    assert "24" in out