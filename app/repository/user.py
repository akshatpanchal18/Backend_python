from sqlalchemy import select
from sqlalchemy.orm import Session

from app.model.user.user import User


class UserRepository:

    @staticmethod
    def get_by_email(
        db: Session,
        email: str,
    ) -> User | None:
        """Fetch a user by email."""

        stmt = select(User).where(User.email == email)

        return db.scalar(stmt)

    @staticmethod
    def get_by_id(
        db: Session,
        user_id: str,
    ) -> User | None:
        """Fetch a user by id."""

        stmt = select(User).where(User.id == user_id)

        return db.scalar(stmt)

    @staticmethod
    def create(
        db: Session,
        email: str,
    ) -> User:
        """Create a new user after OTP verification."""

        user = User(
            email=email,
            is_email_verified=True,
        )

        db.add(user)
        db.commit()
        db.refresh(user)

        return user

    @staticmethod
    def complete_profile(
        db: Session,
        user: User,
        full_name: str,
        mobile_number: str,
    ) -> User:
        """Complete onboarding."""

        user.full_name = full_name
        user.mobile_number = mobile_number
        user.is_profile_completed = True

        db.commit()
        db.refresh(user)

        return user

    @staticmethod
    def verify_mobile(
        db: Session,
        user: User,
    ) -> User:
        """Mark mobile as verified."""

        user.is_mobile_verified = True

        db.commit()
        db.refresh(user)

        return user

    @staticmethod
    def update_last_login(
        db: Session,
        user: User,
    ) -> None:
        """Update audit information on login."""

        db.add(user)
        db.commit()