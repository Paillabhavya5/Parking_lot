from models.Parking_floor import ParkingFloor
from models.Parking_spot import ParkingSpot
from models.status import Status
from models.vehicle import Vehicle
from models.Gate import Gate

class Token:
    def __init__(self, id:int, vehicle:Vehicle, gate:Gate, entry_time, parking_spot: ParkingSpot, parking_floor: ParkingFloor):
        self.id = id
        self.vehicle = vehicle
        self.gate = gate
        self.entry_time = entry_time
        self.parking_spot = parking_spot
        self.parking_floor = parking_floor
        # self.Qr = Qr

