from models.Gate_status import Gate_status
from models.Gate_type import Gate_type
from models.operator import Operator
class Gate:
    def __init__ (self, id:int, gateno:int, gate_status:Gate_status , gate_type:Gate_type, operator:Operator):
        self.id = id
        self.gateno = gateno
        self.gate_status = gate_status
        self.gate_type = gate_type
        self.operator = operator