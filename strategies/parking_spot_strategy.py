from abc import  ABC, abstractmethod
from typing import List

from models.Parking_floor import ParkingFloor
from models.Vehicle_type import VehicleType
from models.Parking_spot import ParkingSpot


class ParkingSpotStrategy(ABC):
    @abstractmethod
    def find_spot(self, vehicle_type: VehicleType, floors: List[ParkingFloor]) -> (ParkingSpot, ParkingFloor):
        pass