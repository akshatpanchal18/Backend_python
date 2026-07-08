from fastapi import Depends
from sqlalchemy.orm import Session
from app.util.responses import ApiResponse
from app.schema.user import GetStartedRequest,VerifyOTPRequest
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
    
    @staticmethod
    async def verify_otp(
    db: Session,
    payload: VerifyOTPRequest
    ):
        stored_otp = RedisService.get_otp(payload.email)

        if stored_otp is None:
            return ApiResponse.error(
            message="OTP expired or not found."
        )

        if str(payload.otp) != stored_otp:
            return ApiResponse.error(
            message="Invalid OTP."
        )

        RedisService.delete_otp(payload.email)

        # Continue login/signup logic

        return ApiResponse.success(
        message="OTP verified successfully."
        )

        