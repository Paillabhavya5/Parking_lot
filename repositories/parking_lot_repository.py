from typing import Dict
from models.Parking_lot import Parkinglot
class ParkingLotRepository:
    def __init__(self):
        self.parking_lots = Dict[int, Parkinglot] = {}

    def find_by_parking_lot_id(self, parking_lot_id: int)->Parkinglot | None:
            if parking_lot_id in self.parking_lots:
                return self.parking_lots[parking_lot_id]
            return None

    def save_parking_lot(self, parking_lot: Parkinglot)-> None:
        self.parking_lots[parking_lot.id] = parking_lot