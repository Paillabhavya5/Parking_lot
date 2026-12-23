from typing import List

from models.Vehicle_type import VehicleType
from models.status import Status
from models.Gate import Gate
from models.Parking_floor import ParkingFloor
class Parkinglot:
    def __init__(self, id:int, name:str, address:str, status:Status, vehicle_type:List[VehicleType], gate:list[Gate], parking_floors:List[ParkingFloor]):
        self.id = id
        self.name = name
        self.address = address
        self.status = status
        self.vehicle_type = vehicle_type
        self.gate = gate
        self.parking_floors = parking_floors

