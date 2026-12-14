from models.Gate import Gate
class Operator:
    def __init__(self, id:int , name:str, Gate:Gate, mobile_no:str ):
        self.id = id
        self.name = name
        self.Gate = Gate
        self.mobile_no = mobile_no
