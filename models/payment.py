from models.bill import Bill
from models.payment_mode import Mode
from models.Payment_status import PaymentStatus

class Payment():
    def __init__(self,id:int , bill: Bill, mode: Mode, status: PaymentStatus, time, reference_ID):
        self.id = id
        self.bill = bill
        self.mode = mode
        self.status = status
        self.time = time
        self.reference_ID = reference_ID
        
