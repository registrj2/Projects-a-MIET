import pytest
from Smart_Home import Speaker


def test_speaker_default_volume(speaker):
    assert speaker.volume == 30


def test_speaker_default_off(speaker):
    assert speaker.power is False


def test_speaker_turn_on_off(speaker):
    speaker.turn_on()
    assert speaker.power is True
    speaker.turn_off()
    assert speaker.power is False


def test_speaker_volume_setter(speaker):
    speaker.volume = 75
    assert speaker.volume == 75


def test_speaker_set_volume_method(speaker):
    speaker.set_volume(10)
    assert speaker.volume == 10


@pytest.mark.parametrize("bad_value", [-1, 101, 1000])
def test_speaker_volume_invalid_raises(speaker, bad_value):
    with pytest.raises(ValueError):
        speaker.volume = bad_value


@pytest.mark.parametrize("value", [0, 50, 100])
def test_speaker_volume_boundary_values(speaker, value):
    speaker.volume = value
    assert speaker.volume == value


def test_speaker_message_of_status(speaker, capsys):
    speaker.turn_on()
    speaker.message_of_status()
    out = capsys.readouterr().out
    assert "включена" in out
    assert "30" in out