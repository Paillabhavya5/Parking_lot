from typing import List

from models.Parking_floor import ParkingFloor
from models.Parking_spot import ParkingSpot
from models.Vehicle_type import VehicleType
from strategies.parking_spot_strategy import ParkingSpotStrategy


class VIPParkingSpotStartegy(ParkingSpotStrategy):
    def find_spot(self, vehicle_type: VehicleType, floors: List[ParkingFloor]) -> (ParkingSpot, ParkingFloor):
        pass