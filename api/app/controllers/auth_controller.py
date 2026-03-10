from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserCreate
from app.security.password import PasswordHandler
from sqlalchemy.exc import SQLAlchemyError
from typing import Optional

class AuthError(Exception):
    pass

class InvalidCredentialsError(AuthError):
    pass

class InsufficientPermissionsError(AuthError):
    pass

class UserDeactivatedError(AuthError):
    pass


def get_user_by_email(db: Session, email: str) -> Optional[User]:
    return db.query(User).filter(User.email == email).first()


def register_user(db: Session, user: UserCreate) -> Optional[User]:
    existing_user = get_user_by_email(db, user.email)

    if existing_user:
        return None

    user_dict = user.model_dump(exclude={"password", "confirm_password"})
    user_dict["role"] = "admin"
    db_user = User(**user_dict)
    db_user.hashed_password = PasswordHandler.hash_password(user.password)

    try:
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user
    except SQLAlchemyError:
        db.rollback()
        raise


def authenticate_user(db: Session, email: str, password: str) -> User:

    # UNA SOLA CONSULTA
    user = get_user_by_email(db, email)
    
    # 1. ¿Existe?
    if not user:
        raise InvalidCredentialsError()

    # 2. ¿Clave correcta?
    if not PasswordHandler.verify_password(password, user.hashed_password):
        raise InvalidCredentialsError()
        
    # 3. ¿Es admin?
    if user.role not in ["admin", "superadmin"]:
        raise InsufficientPermissionsError()
        
    # 4. ¿Está activo?
    if not user.is_active:
        raise UserDeactivatedError()

    return user

def verify_role(db: Session, email: str) -> Optional[User]:

    user = get_user_by_email(db, email)

    if not user:
        return None

    if user.role not in ["admin", "superadmin"]:
        return None
