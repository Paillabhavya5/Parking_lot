from abc import ABC,abstractmethod

from models.token import Token


class FeeCalculationStrategy(ABC):
    @abstractmethod
    def calculate_bill(self, token: Token):
        pass
