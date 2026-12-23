from datetime import datetime

from models.token import Token
from models.Vehicle_type import VehicleType
from models.Parking_lot import Parkinglot
from models.bill import Bill
from repositories.gate_repositoies import GateRepository
from repositories.parking_lot_repository import ParkingLotRepository
from repositories.token_repository import TokenRepository
from repositories.vehicle_repository import VehicleRepository
from strategies.hourly_fee_calculation_strategy import HourlyFeeCalculationStrategy
from strategies.random_parking_spot_strategy import RandomParkingSpotStartegy
from strategies.parking_spot_strategy import ParkingSpotStrategy


class TicketService:
    def __init__(self):
        self._counter_ticket= 1
        self._counter_bill = 1
        self.vehicle_repo = VehicleRepository()
        self.parking_lot_repo = ParkingLotRepository()
        self.gate_repo = GateRepository()
        self.token_repo = TokenRepository()
        self.parking_strategy = RandomParkingSpotStartegy()
        self.fee_calculation_strategy = HourlyFeeCalculationStrategy()

    def generate_ticket(self,license_plate: str, vehicle_type: VehicleType,
                        mobile_number : str | None,parking_lot_id: int,entry_gate_id: int) -> Token:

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

    def generate_bill(self, token: Token, parking_lot: Parkinglot, exit_gate_id: int)-> Bill:
        exit_gate = self.gate_repo.find_by_gate_id(exit_gate_id)
        if exit_gate is None:
            raise RuntimeError("No such exit gate id exists")
        amount = self.fee_calculation_strategy(token)
        bill = Bill()
        bill.id = self._counter_bill
        self._counter_bill += 1
        bill.token = token
        bill.exit_time = datetime.now()
        bill.gate = exit_gate
        bill.amount = amount
        return bill


