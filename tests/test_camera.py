import pytest


def test_by_camera_turn_off_or_on(camera):
    assert camera.record() is False
    camera.start_record()
    camera.message_of_status()
    assert camera.record() is True
    camera.stop_record()
    assert camera.record() is True

def test_camera_default_not_recording(camera):
    assert camera.record is False

def test_camera_default_recording(camera):
    assert camera.record is True

def test_camera_switch_record(camera):
    camera.turn_on()
    camera.start_record()
    camera.turn_off()
    assert camera.power is False
    assert camera.record is False

def test_camera_switch_record_is_turn_on(camera):
    camera.turn_on()
    camera.start_record()
    camera.start_record()
    assert camera.record is True
    assert camera.power is True
