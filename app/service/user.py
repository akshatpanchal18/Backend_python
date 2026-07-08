from fastapi import Depends
from sqlalchemy.orm import Session
from app.util.responses import ApiResponse
from app.schema.user import GetStartedRequest
from app.repository.user import UserRepository
from app.service.otp_service import OTPService
from app.service.redis_service import RedisService

class UserService:

    @staticmethod
    async def get_started(
        db: Session,
        payload: GetStartedRequest,
    ):
        # Check if user exists
        find_user = UserRepository.get_by_email(db,email=payload.email)
        
        # Generate OTP
        # otp = OTPService.generate()
        otp = 123456
        
        # Store OTP in Redis
        RedisService.save_otp(
            payload.email,
            otp,
        )

        # Send email

        return ApiResponse.success(
            message="OTP sent successfully."
        )