from fastapi import Depends
from sqlalchemy.orm import Session

from app.config.db import get_db
from app.schema.user import GetStartedRequest,VerifyOTPRequest
from app.service.user import UserService

class UserController:

    @staticmethod
    async def get_started(
        payload: GetStartedRequest,
        db: Session = Depends(get_db),
    ):
        return await UserService.get_started(
            db=db,
            payload=payload,
        )

    @staticmethod
    async def verify_otp(
        payload:VerifyOTPRequest,
        db:Session=Depends(get_db)
    ):
        return await UserService.verify_otp(db=db,payload=payload)