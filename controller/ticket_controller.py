from dtos.generate_bill_request_dto import GenerateBillRequestDto
from dtos.generate_bill_response_Dto import GenerateBillResponseDto
from dtos.issue_ticket_request_dto import IssueTicketRequestDto
from dtos.issue_ticket_response_dto import IssueTicketResponseDto
from dtos.response_status import ResponseStatus
from models.token import Token
from services.ticket_service import TicketService


class TicketController:
    def __init__(self):
        self.ticket_service =  TicketService()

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

    def generate_bill(self, generateBillRequestDTO: GenerateBillRequestDto):
        response = GenerateBillResponseDto()
        try:
            bill = self.ticket_service.generate_bill()
            response.id = bill.id
            response.response_status = ResponseStatus.SUCCESS

        except Exception as e:
            response.id = -1
            response.response_status = ResponseStatus.FAILURE


    # def payment(self):
    #     pass
