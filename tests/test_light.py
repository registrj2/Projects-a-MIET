import pytest


def test_light_default_state(lamp):
    assert lamp.power is False


def test_light_turn_on_off(lamp):
    lamp.turn_on()
    assert lamp.power is True
    lamp.turn_off()
    assert lamp.power is False


def test_light_set_get_brightness(lamp):
    lamp.light = 80
    assert lamp.light == 80


def test_light_set_brightness_method(lamp):
    lamp.set_brightness(25)
    assert lamp.light == 25


@pytest.mark.parametrize("bad_value", [-1, 101, 1000, -100])
def test_light_invalid_brightness_raises(lamp, bad_value):
    with pytest.raises(ValueError):
        lamp.light = bad_value


@pytest.mark.parametrize("bad_value", ["ярко", 4.2, None])
def test_light_brightness_wrong_type_raises(lamp, bad_value):
    with pytest.raises(ValueError):
        lamp.light = bad_value


@pytest.mark.parametrize("value", [0, 50, 100])
def test_light_brightness_boundary_ok(lamp, value):
    lamp.light = value
    assert lamp.light == value


def test_light_brightness_preserved_after_toggle(lamp):
    lamp.light = 55
    lamp.turn_on()
    lamp.turn_off()
    assert lamp.light == 55


def test_light_message_of_status_prints(lamp, capsys):
    lamp.turn_on()
    lamp.message_of_status()
    out = capsys.readouterr().out
    assert "включена" in out
    assert "40" in out