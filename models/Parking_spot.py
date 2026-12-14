from models.Vehicle_type import VehicleTypes
from models.status import Status
class Parking_spot:
    def __init__(self,id:int, number:str, type:VehicleTypes, status:Status):
        self.id = id
        self.number = number
        self.type = type
        self.status = status


