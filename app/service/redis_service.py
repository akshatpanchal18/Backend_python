# app/service/redis_service.py

from app.config.redis import redis_client


class RedisService:

    OTP_EXPIRY = 600  # 10 minutes

    @staticmethod
    def save_otp(email: str, otp: str):
        redis_client.setex(
            f"otp:{email}",
            RedisService.OTP_EXPIRY,
            otp,
        )

    @staticmethod
    def get_otp(email: str):
        otp = redis_client.get(f"otp:{email}")
        return otp.decode() if otp else None


    @staticmethod
    def delete_otp(email: str):
        redis_client.delete(f"otp:{email}")