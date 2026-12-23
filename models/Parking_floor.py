from models.status import Status
from models.Parking_spot import ParkingSpot
from typing import List
class ParkingFloor:
    def __init__(self, id:int, floor_no:int,  status:Status, parking_spots:List[ParkingSpot]):
        self.id = id
        self.floor_no = floor_no
        self.status = status
        self.parking_spots = parking_spots