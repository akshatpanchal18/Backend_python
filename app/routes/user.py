# app/router/user.py

from fastapi import APIRouter

from app.controller.user import UserController

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)

router.add_api_route(
    "/get-started",
    UserController.get_started,
    methods=["POST"],
    summary="Send OTP",
)

# router.add_api_route(
#     "/verify-otp",
#     UserController.verify_otp,
#     methods=["POST"],
#     summary="Verify OTP",
# )

# router.add_api_route(
#     "/complete-profile",
#     UserController.complete_profile,
#     methods=["POST"],
#     summary="Complete Profile",
# )

# router.add_api_route(
#     "/refresh-token",
#     UserController.refresh_token,
#     methods=["POST"],
#     summary="Refresh Access Token",
# )

# router.add_api_route(
#     "/logout",
#     UserController.logout,
#     methods=["POST"],
#     summary="Logout",
# )