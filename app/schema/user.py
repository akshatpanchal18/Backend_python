from pydantic import BaseModel, ConfigDict, EmailStr,Field


class GetStartedRequest(BaseModel):
    email: EmailStr

    model_config = ConfigDict(
        str_strip_whitespace=True
    )
class VerifyOTPRequest(BaseModel):
    email: EmailStr

    otp: str = Field(
        min_length=6,
        max_length=6,
        pattern=r"^\d{6}$"
    )

    model_config = ConfigDict(
        str_strip_whitespace=True
    )
class CompleteProfileRequest(BaseModel):

    full_name: str = Field(
        min_length=2,
        max_length=150
    )

    mobile_number: str = Field(
        pattern=r"^\+[1-9]\d{7,14}$"
    )

    model_config = ConfigDict(
        str_strip_whitespace=True
    )
class VerifyOTPResponse(BaseModel):
    access_token: str
    refresh_token: str

    is_new_user: bool
    is_profile_completed: bool