import pytest
from Smart_home import (
    SmartHome, Light, Thermostat, Camera, Speaker, User, Role
)


@pytest.fixture
def home():
    return SmartHome()


@pytest.fixture
def lamp():
    return Light("L1", "Лампа в гостиной", light=40)


@pytest.fixture
def camera():
    return Camera("C1", "Камера во дворе")


@pytest.fixture
def thermostat():
    return Thermostat("T1", "Термостат на балконе", temp=24)


@pytest.fixture
def speaker():
    return Speaker("S1", "Колонка на кухне", volume=30)


@pytest.fixture
def admin():
    return User("admin", Role.ADMIN)


@pytest.fixture
def resident():
    return User("resident", Role.RESIDENT)


@pytest.fixture
def guest():
    return User("guest", Role.GUEST)


@pytest.fixture
def home_with_devices(home, admin, lamp, thermostat, camera):
    for device in (lamp, thermostat, camera):
        home.append_device(admin, device)
    return home