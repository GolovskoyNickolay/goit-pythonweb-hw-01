from task1.abstract_vehicle import AbstractVehicle
from task1.car import Car
from task1.motorcycle import Motorcycle
from task1.vehicle_factory import VehicleFactory


class EUVehicleFactory(VehicleFactory):
    def create_car(self) -> AbstractVehicle:
        return Car("Volkswagen (EU)", "Golf")

    def create_motorcycle(self) -> AbstractVehicle:
        return Motorcycle("BMW (EU)", "R 1250R")
