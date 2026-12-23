from models.token import Token
from models.Vehicle_type import VehicleType
from strategies.fee_calculation_strategy import FeeCalculationStrategy


class FlatFeeCalculationStrategy(FeeCalculationStrategy):
    def calculate_bill(self, token: Token)-> float:
        if token.vehicle.vehicle_type == VehicleType.FOUR_WHEELER:
            return 100.0
        elif token.vehicle.vehicle_type == VehicleType.TWO_WHEELER:
            return 50.0
        elif token.vehicle.vehicle_type == VehicleType.HEAVY_VEHICLE:
            return 250.0
        else:
            return 100.0

