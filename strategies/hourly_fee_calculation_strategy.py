from asyncio import tasks
from typing import Dict
from math import ceil
from models.token import Token
from models.Vehicle_type import VehicleType
from strategies.fee_calculation_strategy import FeeCalculationStrategy
from datetime import datetime


class HourlyFeeCalculationStrategy(FeeCalculationStrategy):
    def __init__(self):
        self.hourly_rates: Dict[VehicleType, float] = {VehicleType.TWO_WHEELER: 20.0,
                             VehicleType.FOUR_WHEELER: 50.0,
                             VehicleType.HEAVY_VEHICLE: 150.0,
                             VehicleType.EV_FOUR_WHEELER: 80.0}
    def calculate_bill(self, token: Token)-> float:
        total_time = datetime.now() - token.entry_time
        hours = ceil(total_time/3600)
        vehicle_type = token.vehicle.vehicle_type
        return self.hourly_rates[vehicle_type]* hours


