from task1.abstract_vehicle import AbstractVehicle
from task1.car import Car
from task1.motorcycle import Motorcycle
from task1.vehicle_factory import VehicleFactory


class USVehicleFactory(VehicleFactory):
    def create_car(self) -> AbstractVehicle:
        return Car("Chevrolet (US)", "Impala 1967")

    def create_motorcycle(self) -> AbstractVehicle:
        return Motorcycle("Harley-Davidson (US)", "Street 750")
