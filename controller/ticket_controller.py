from dtos.issue_ticket_request_dto import IssueTicketRequestDto
from dtos.issue_ticket_response_dto import IssueTicketResponseDto
from dtos.response_status import ResponseStatus
from models.token import Token
class ParkingController:
    def __init__(self, ticket_service):
        self.ticket_service = ticket_service

    #ISSUE TICKET
    def issue_ticket(self, issueTicketRequestDTO: IssueTicketRequestDto):
        response = IssueTicketResponseDto()
        try:
            token: Token = self.ticket_service.generate_ticket(issueTicketRequestDTO.license_plate, issueTicketRequestDTO.vehicle_type,
                                                issueTicketRequestDTO.mobile_number, issueTicketRequestDTO.parking_lot_id,
                                                issueTicketRequestDTO.entry_gate_id)


            response.id = token.id
            response.responseStatus = ResponseStatus.SUCCESS
        except Exception as e:
            response.id = -1
            response.responseStatus = ResponseStatus.FAILURE

    #client -> controller using DTO --> services--> respository

    def generate_bill(self):
        pass

    def payment(self, bill_id: int, amount: float, payment_mode: str):
        pass
