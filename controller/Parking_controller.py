class ParkingController:
    def __init__(self, parking_service):
        self.parking_service = parking_service

    def vehicle_entry(self, gate_id: int, vehicle_number: str, vehicle_type: str):
        pass

    def get_parking_spot(self, vehicle_type: str):
        pass

    def vehicle_exit(self, token_id: int, gate_id: int):
        pass

    def payment(self, bill_id: int, amount: float, payment_mode: str):
        pass
