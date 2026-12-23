from models.Vehicle_type import VehicleType
class IssueTicketRequestDto:
    def __init__(self,license_plate: str, vehicle_type: VehicleType,
                        mobile_number : str | None,parking_lot_id: int,entry_gate_id: int):
        self.license_plate = license_plate
        self.vehicle_type = vehicle_type
        self.mobile_number = mobile_number
        self.parking_lot_id = parking_lot_id
        self.entry_gate_id = entry_gate_id