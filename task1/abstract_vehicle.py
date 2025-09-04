import abc


class AbstractVehicle(abc.ABC):
    @abc.abstractmethod
    def start_engine(self) -> None:
        pass
