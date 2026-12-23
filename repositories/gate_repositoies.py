from typing import Dict
from models.Gate import  Gate
class GateRepository:
    def __init__(self):
        self.gates:Dict[int, Gate] = {}

    def find_by_gate_id(self, gate_id : int) -> Gate |None:
        if gate_id in self.gates:
            return self.gates[gate_id]
        return None