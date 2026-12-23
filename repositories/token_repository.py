from typing import Dict

from models.token import Token


class TokenRepository:
    def __init__(self):
        self.tokens:Dict[int, Token] = {}

    def find_token_by_id(self, token_id: int)-> Token | None:
        if token_id in self.tokens:
            return self.tokens[token_id]
        else: return None
