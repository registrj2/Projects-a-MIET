from abc import ABC, abstractmethod
from enum import Enum


class Role(Enum):
    ADMIN = "администратор"
    RESIDENT = "житель"
    GUEST = "гость"


class PermissionDeniedError(Exception):
class Device(ABC):

    def __init__(self, id: str, name: str, power: bool = False):
        self._id = id
        self._name = name
        self._power = False

    @property
    def id(self) -> str:
        return self._id

    @property
    def name(self) -> str:
        return self._name

    @property
    def power(self) -> bool:
        return self._power

    @abstractmethod
    def message_of_status(self) -> None:
        pass

    @abstractmethod
    def turn_on(self) -> None:
        pass

    @abstractmethod
    def turn_off(self) -> None:
        pass


class Light(Device):

    def __init__(self, id: str, name: str, power: bool = False, light: int = 100):
        super().__init__(id, name, power)
        self.light = light

    def message_of_status(self) -> None:
        state = "включена" if self._power else "выключена"
        print(f"Лампа '{self._name}' {state}, яркость {self.__light}")

    def turn_on(self) -> None:
        self._power = True

    def turn_off(self) -> None:
        self._power = False

    @property
    def light(self) -> int:
        return self.__light

    @light.setter
    def light(self, another: int) -> None:
        if not isinstance(another, int) or another < 0 or another > 100:
            raise ValueError("Яркость лежит в диапазоне от 0 до 100")
        self.__light = another

    def set_brightness(self, value: int) -> None:
        self.light = value


class Thermostat(Device):

    MIN_TEMP = 5
    MAX_TEMP = 35

    def __init__(self, id: str, name: str, power: bool = False, temp: float = 20, target: float = None):
        super().__init__(id, name, power)
        self.__temp = temp
        self.target = temp if target is None else target

    def message_of_status(self) -> None:
        state = "включен" if self._power else "выключен"
        print(f"Термостат '{self._name}' {state}, сейчас {self.__temp}, цель {self.__target}")

    def turn_on(self) -> None:
        self._power = True

    def turn_off(self) -> None:
        self._power = False

    @property
    def temp(self) -> float:
        return self.__temp

    @temp.setter
    def temp(self, another: float) -> None:
        self.__temp = another

    @property
    def target(self) -> float:
        return self.__target

    @target.setter
    def target(self, another: float) -> None:
        if another < self.MIN_TEMP or another > self.MAX_TEMP:
            raise ValueError(f"Температура лежит в диапазоне от {self.MIN_TEMP} до {self.MAX_TEMP}")
        self.__target = another

    def set_temperature(self, value: float) -> None:
        self.target = value


class Camera(Device):

    def __init__(self, id: str, name: str, power: bool = False, record: bool = False):
        super().__init__(id, name, power)
        self.__record = record

    def message_of_status(self) -> None:
        state = "включена" if self._power else "выключена"
        record = "записывает" if self.__record else "не пишет"
        print(f"Камера '{self._name}' {state} и {record}")

    def turn_on(self) -> None:
        self._power = True

    def turn_off(self) -> None:
        self._power = False
        self.__record = False

    @property
    def record(self) -> bool:
        return self.__record

    def start_record(self) -> None:
        if not self._power:
            raise RuntimeError("Камера выключена")
        self.__record = True

    def stop_record(self) -> None:
        self.__record = False


class Speaker(Device):

    def __init__(self, id: str, name: str, power: bool = False, volume: int = 30):
        super().__init__(id, name, power)
        self.volume = volume

    def message_of_status(self) -> None:
        state = "включена" if self._power else "выключена"
        print(f"Колонка '{self._name}' {state}, громкость {self.__volume}")

    def turn_on(self) -> None:
        self._power = True

    def turn_off(self) -> None:
        self._power = False

    @property
    def volume(self) -> int:
        return self.__volume

    @volume.setter
    def volume(self, another: int) -> None:
        if not isinstance(another, int) or another < 0 or another > 100:
            raise ValueError("Громкость лежит в диапазоне от 0 до 100")
        self.__volume = another

    def set_volume(self, value: int) -> None:
        self.volume = value


class User:

    SWITCH_COMMANDS = ("turn_on", "turn_off")

    def __init__(self, name: str, role: Role):
        self._name = name
        self._role = role

    @property
    def name(self) -> str:
        return self._name

    @property
    def role(self) -> Role:
        return self._role

    def can_add(self) -> bool:
        return self._role in (Role.ADMIN, Role.RESIDENT)

    def can_remove(self) -> bool:
        return self._role == Role.ADMIN

    def can_control(self, device: Device, command: str) -> bool:
        if self._role == Role.ADMIN:
            return True
        if self._role == Role.RESIDENT:
            return isinstance(device, (Light, Thermostat))
        if self._role == Role.GUEST:
            return isinstance(device, Light) and command in self.SWITCH_COMMANDS
        return False


class SmartHome:

    def __init__(self, Devices: list = None):
        self._devices = []
        for i in Devices or []:
            self._devices.append(i)

    @property
    def devices(self) -> list:
        return list(self._devices)

    def append_device(self, user: User, device: Device) -> None:
        if not user.can_add():
            raise PermissionDeniedError(f"{user.name} ({user.role.value}) не может добавлять устройства")
        if self.find_device(device.id) is not None:
            raise ValueError(f"Устройство с id '{device.id}' уже существует")
        self._devices.append(device)

    def remove_device(self, user: User, device_id: str) -> None:
        if not user.can_remove():
            raise PermissionDeniedError(f"{user.name} ({user.role.value}) не может удалять устройства")
        device = self.find_device(device_id)
        if device is None:
            raise KeyError(f"Устройство '{device_id}' не найдено")
        self._devices.remove(device)

    def find_device(self, device_id: str):
        for device in self._devices:
            if device.id == device_id:
                return device
        return None

    def control_device(self, user: User, device_id: str, command: str, **kwargs):
        device = self.find_device(device_id)
        if device is None:
            raise KeyError(f"Устройство '{device_id}' не найдено")
        if not user.can_control(device, command):
            raise PermissionDeniedError(
                f"{user.name} ({user.role.value}) не может выполнить '{command}' для '{device.name}'"
            )
        action = getattr(device, command, None)
        if command.startswith("_") or not callable(action):
            raise AttributeError(f"Устройство '{device.name}' не поддерживает команду '{command}'")
        return action(**kwargs)


def main() -> None:
    home = SmartHome()
    admin = User("Аня", Role.ADMIN)
    resident = User("Пётр", Role.RESIDENT)
    guest = User("Иван", Role.GUEST)

    lamp = Light("L1", "Лампа в гостиной", light=50)
    thermostat = Thermostat("T1", "Термостат в спальне", temp=22)
    camera = Camera("C1", "Камера у входа")
    speaker = Speaker("S1", "Колонка на кухне")

    for device in (lamp, thermostat, camera, speaker):
        home.append_device(admin, device)

    home.control_device(admin, "L1", "turn_on")
    home.control_device(admin, "C1", "turn_on")
    home.control_device(admin, "C1", "start_record")
    home.control_device(resident, "T1", "set_temperature", value=25)
    home.control_device(resident, "L1", "set_brightness", value=80)
    home.control_device(guest, "L1", "turn_off")

    for user, device_id, command, kwargs in (
        (guest, "T1", "set_temperature", {"value": 25}),
        (guest, "C1", "turn_off", {}),
        (resident, "C1", "stop_record", {}),
    ):
        try:
            home.control_device(user, device_id, command, **kwargs)
        except PermissionDeniedError:
            pass

    try:
        home.remove_device(resident, "L1")
    except PermissionDeniedError:
        pass
            
    for bad_call in (lambda: lamp.set_brightness(150), lambda: thermostat.set_temperature(100)):
        try:
            bad_call()
        except ValueError:
            pass

    home.remove_device(admin, "S1")

    print("MIET")


if __name__ == "__main__":
    main()