from models.token import Token
from models.Parking_lot import Parkinglot
class GenerateBillRequestDto:
    def __init__(self, token: Token, parking_lot_id: int, exit_gate_id: int):
        self.token = token
        self.parking_lot_id = parking_lot_id
        self.exit_gate_id = exit_gate_id
