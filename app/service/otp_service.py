# app/service/otp_service.py

import secrets


class OTPService:

    @staticmethod
    def generate(length: int = 6) -> str:
        return f"{secrets.randbelow(10 ** length):0{length}d}"