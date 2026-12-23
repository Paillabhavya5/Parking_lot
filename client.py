#1 add some parking lots to the parking repository
#create a parking lot repo and save it
#2 create one ticketContoller object
#3. issue a ticket by passing respective fields
#4. generate a bill
from controller import ticket_controller
from dtos import issue_ticket_request_dto, generate_bill_request_dto
from dtos.generate_bill_response_Dto import GenerateBillResponseDto
from dtos.issue_ticket_response_dto import IssueTicketResponseDto
from dtos.response_status import ResponseStatus
from models.Parking_lot import Parkinglot
from models.operator import Operator
from models.Gate import Gate
from models.Parking_floor import ParkingFloor
from models.Gate_type import GateType
from models.Parking_spot import ParkingSpot
from models.Vehicle_type import VehicleType
from models.status import Status
from repositories.parking_lot_repository import ParkingLotRepository
from controller.ticket_controller import TicketController
from dtos.issue_ticket_request_dto import IssueTicketRequestDto
from dtos.generate_bill_request_dto import GenerateBillRequestDto
from repositories.token_repository import TokenRepository


def main():
    operator = Operator(1, "EMP-1", "Ravi")
    entry_gate = Gate(1, 1, GateType.ENTRY, operator)
    exit_gate = Gate(2, 2, GateType.EXIT, operator)
    floor1 = ParkingFloor(1, 1, Status.AVAILABLE)
    floor1.add_parking_spot(ParkingSpot(1, 101, VehicleType.FOUR_WHEELER))
    floor1.add_parking_spot(ParkingSpot(2, 102, VehicleType.TWO_WHEELER))
    floor2= ParkingFloor(1, 2, Status.AVAILABLE)
    floor2.add_parking_spot(ParkingSpot(1, 201, VehicleType.FOUR_WHEELER))
    floor2.add_parking_spot(ParkingSpot(2, 202, VehicleType.TWO_WHEELER))
    parking_lot = Parkinglot()
    parking_lot.id = 1
    parking_lot.vehicle_type = [VehicleType.FOUR_WHEELER, VehicleType.TWO_WHEELER, VehicleType.HEAVY_VEHICLE]
    parking_lot.status = Status.AVAILABLE
    parking_lot.parking_floors = [floor1, floor2]
    parking_lot.name = "Airport"
    parking_lot.gate = [entry_gate, exit_gate]
    # #parking_lot = (ParkingLot.get_builder()
    #                .set_id(1)
    #                .set_name("City Parking")
    #                .set_address("Hyderabad")
    #                .set_parking_floor_list([floor])
    #                .set_gates([entry_gate, exit_gate])
    #                .set_allowed_vehicle_type([VehicleType.FOUR_WHEELER, VehicleType.TWO_WHEELER])
    #                .build())

    parking_lot_repo = ParkingLotRepository()
    parking_lot_repo.save_parking_lot(parking_lot)

    ticket_controller = TicketController()
    issue_ticket_request_dto = IssueTicketRequestDto("TS02BR2022", VehicleType.FOUR_WHEELER, "+9199999999", 1, 1)
    response: IssueTicketResponseDto = ticket_controller.issue_ticket(issue_ticket_request_dto)

    if response.responseStatus == ResponseStatus.SUCCESS:
        token_id = response.id
    token_repo = TokenRepository()
    token = token_repo.find_token_by_id(token_id)

    if token is not None:
        generate_bill_request_dto = GenerateBillRequestDto(token, 1, 2)
        response: GenerateBillResponseDto = ticket_controller.generate_bill(generate_bill_request_dto)

        if response.response_status == ResponseStatus.SUCCESS:
            print(response.amount)



