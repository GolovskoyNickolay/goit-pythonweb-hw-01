import abc

from .abstract_vehicle import AbstractVehicle


class VehicleFactory(abc.ABC):
    @abc.abstractmethod
    def create_car(self) -> AbstractVehicle:
        pass

    @abc.abstractmethod
    def create_motorcycle(self) -> AbstractVehicle:
        pass
