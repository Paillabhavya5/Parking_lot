from typing import Dict

from models.vehicle import Vehicle
from models.Vehicle_type import VehicleType


class VehicleRepository:
    def __init__(self):
        self.vehicles: Dict[str, Vehicle] = {}

    def find_by_license_plate(self, license_plate: str)-> Vehicle | None:
        if license_plate in self.vehicles :
            return self.vehicles[license_plate]
        else:
            return None

    def save_vehicle(self, license_plate: str, vehicle_type: VehicleType,
                        mobile_number : str | None):
        self.vehicles[license_plate] = Vehicle(license_plate, vehicle_type, mobile_number )