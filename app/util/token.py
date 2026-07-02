from datetime import datetime, timedelta, timezone
from typing import Any

from jose import JWTError, jwt

from app.config.setting import settings


class JWTService:
    @staticmethod
    def create_access_token(
        subject: str,
        additional_claims: dict[str, Any] | None = None,
    ) -> str:

        payload = {
            "sub": subject,
            "type": "access",
            "exp": datetime.now(timezone.utc)
            + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES),
            "iat": datetime.now(timezone.utc),
        }

        if additional_claims:
            payload.update(additional_claims)

        return jwt.encode(
            payload,
            settings.JWT_SECRET_KEY,
            algorithm=settings.JWT_ALGORITHM,
        )

    @staticmethod
    def create_refresh_token(
        subject: str,
    ) -> str:

        payload = {
            "sub": subject,
            "type": "refresh",
            "exp": datetime.now(timezone.utc)
            + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS),
            "iat": datetime.now(timezone.utc),
        }

        return jwt.encode(
            payload,
            settings.JWT_SECRET_KEY,
            algorithm=settings.JWT_ALGORITHM,
        )

    @staticmethod
    def verify_token(
        token: str,
        expected_type: str | None = None,
    ) -> dict:

        try:
            payload = jwt.decode(
                token,
                settings.JWT_SECRET_KEY,
                algorithms=[settings.JWT_ALGORITHM],
            )

            if expected_type and payload.get("type") != expected_type:
                raise ValueError("Invalid token type")

            return payload

        except JWTError as exc:
            raise ValueError("Invalid or expired token") from exc