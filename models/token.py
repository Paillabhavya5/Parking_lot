from models.status import Status
from models.vehicle import Vehicle
from models.Gate import Gate

class Token:
    def __init__(self, id:int, vehicle:Vehicle, gate:Gate, entry_time, Qr):
        self.id = id
        self.vehicle = vehicle
        self.gate = gate
        self.entry_time = entry_time
        self.Qr = Qr

