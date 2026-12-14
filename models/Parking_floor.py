from models.status import Status
from models.Parking_spot import Parking_spot
class ParkingFloor:
    def __init__(self, id:int, floor_no:int,  status:Status, parking_spot:Parking_spot):
        self.id = id
        self.floor_no = floor_no
        self.status = status
        self.parking_spot = parking_spot