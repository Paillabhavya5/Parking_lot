from models.Vehicle_type import VehicleType

class Vehicle:
    def __init__(self,vechicle_no:str, vehicle_type:VehicleType, mobile_no:str | None):
        self.vechicle_no = vechicle_no
        self.vehicle_type = vehicle_type
        self.mobile_no = mobile_no
        