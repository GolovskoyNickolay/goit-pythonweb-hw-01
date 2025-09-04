from task1.factory.eu_vehicle_factory import EUVehicleFactory
from task1.factory.us_vehicle_factory import USVehicleFactory


class Example:
    def run(self) -> None:
        eu_factory = EUVehicleFactory()
        eu_car = eu_factory.create_car()
        eu_car.start_engine()
        eu_moto = eu_factory.create_motorcycle()
        eu_moto.start_engine()

        us_factory = USVehicleFactory()
        us_car = us_factory.create_car()
        us_car.start_engine()
        us_moto = us_factory.create_motorcycle()
        us_moto.start_engine()
