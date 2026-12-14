from models.Vehicle_type import VehicleTypes

class Vehicle:
    def __init__(self,vechicle_no:str, vehicle_type:VehicleTypes, mobile_no:str):
        self.vechicle_no = vechicle_no
        self.vehicle_type = vehicle_type
        self.mobile_no = mobile_no
        