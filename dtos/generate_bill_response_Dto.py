from dtos.response_status import ResponseStatus


class GenerateBillResponseDto:
    def __init__(self):
        self.id: int = 0
        self.amount: float = 0.0
        self.response_status: ResponseStatus | None = None