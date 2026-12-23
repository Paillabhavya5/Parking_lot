from datetime import datetime

from models.token import Token
from models.Vehicle_type import VehicleType
from repositories.gate_repositoies import GateRepository
from repositories.parking_lot_repository import ParkingLotRepository
from repositories.vehicle_repository import VehicleRepository
from strategies.random_parking_spot_strategy import RandomParkingSpotStartegy
from strategies.parking_spot_strategy import ParkingSpotStrategy


class TicketServce:
    def __init__(self, vehicle_repo : VehicleRepository,parking_lot_repo: ParkingLotRepository,
                 gate_repo: GateRepository, parking_strategy: ParkingSpotStrategy):
        self._counter = 1
        self.vehicle_repo = vehicle_repo
        self.parking_lot_repo = parking_lot_repo
        self.gate_repo = gate_repo
        self.parking_strategy = RandomParkingSpotStartegy()

    def generate_ticket(self,license_plate: str, vehicle_type: VehicleType,
                        mobile_number : str | None,parking_lot_id: int,entry_gate_id: int) -> Token | None:

        vehicle = self.vehicle_repo.find_by_license_plate(license_plate)
        if vehicle is None:
            self.vehicle_repo.save_vehicle(license_plate, vehicle_type, mobile_number)

        parking_lot = self.parking_lot_repo.find_by_parking_lot_id(parking_lot_id)
        if parking_lot is None:
            raise RuntimeError("No parking lot with this parking id exists")

        gate = self.gate_repo.find_by_gate_id(entry_gate_id)
        if gate is None:
            raise RuntimeError("No Gate with this gate id exists")

        parking_spot, parking_floor = self.parking_strategy.find_spot(vehicle_type,parking_lot.parking_floors)

        token = Token()
        token.id = self._counter
        self._counter += 1
        token.vehicle = vehicle
        token.gate = gate
        token.entry_time = datetime.now()
        token.parking_spot = parking_spot
        token.parking_floor = parking_floor

        return token


