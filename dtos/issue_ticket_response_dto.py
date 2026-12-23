from dtos.response_status import ResponseStatus


class IssueTicketResponseDto:
    def __init__(self):
        self.id = 0;
        self.responseStatus: ResponseStatus | None = None