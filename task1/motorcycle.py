import logging

from .abstract_vehicle import AbstractVehicle


class Motorcycle(AbstractVehicle):
    def __init__(self, manufacturer, model):
        self.manufacturer = manufacturer
        self.model = model

    def start_engine(self) -> None:
        logging.info(f"{self.manufacturer} {self.model}: Мотор заведено")
