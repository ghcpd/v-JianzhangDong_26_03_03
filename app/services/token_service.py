from hashlib import sha256


class TokenService:

    def generate(self, value: str) -> str:
        return sha256(value.encode()).hexdigest()