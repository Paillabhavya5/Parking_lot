from models.Vehicle_type import VehicleType
from models.status import Status
class ParkingSpot:
    def __init__(self,id:int, number:str, type:VehicleType, status:Status):
        self.id = id
        self.number = number
        self.type = type
        self.status = status


