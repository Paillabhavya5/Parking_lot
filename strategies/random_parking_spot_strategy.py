from typing import List

from models.Parking_floor import ParkingFloor
from models.Vehicle_type import VehicleType
from models.status import Status
from models.Parking_spot import ParkingSpot
from strategies.parking_spot_strategy import ParkingSpotStrategy
class RandomParkingSpotStartegy(ParkingSpotStrategy):
    def find_spot(self, vehicle_type: VehicleType, floors: List[ParkingFloor]) -> (ParkingSpot, ParkingFloor):
        for floor in floors:
            if floor.status == Status.AVAILABLE:
                for spot in floor.parking_spots:
                    if spot.type == vehicle_type and spot.status == Status.AVAILABLE :
                        return (spot, floor)

