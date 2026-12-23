from datetime import datetime

from models.token import Token
from models.Gate import Gate


class Bill:
    def __init__(self, id:int, token:Token, exit_time:datetime, gate:Gate, amount):
        self.id = id
        self.token = token
        self.exit_time = exit_time
        self.gate = gate
        self.amount = amount
