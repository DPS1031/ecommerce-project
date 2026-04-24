from datetime import timedelta
from fastapi import APIRouter, HTTPException, status, Response, Depends
from sqlalchemy.orm import Session
from app.schemas.auth import LoginRequest, LoginResponse
from app.schemas.user import UserResponse, UserCreate
from app.security.jwt_handler import JWTHandler, get_current_admin
from app.security.password import PasswordHandler
from app.database.session import get_db
from app.models.user import User
from app.controllers import auth_controller
from app.controllers.auth_controller import (
    InvalidCredentialsError,
    InsufficientPermissionsError,
    UserDeactivatedError,
)

router = APIRouter(prefix="/api/v1/auth", tags=["Auth"])


@router.post(
    "/register",
    summary="Create new users" ,
    description="register new users as admins",
    response_model=UserResponse, 
    status_code=status.HTTP_201_CREATED
)
def register(user_in: UserCreate, db: Session = Depends(get_db)):

    new_user = auth_controller.register_user(db, user=user_in)

    if not new_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El correo electrónico ya está registrado.",
        )

    return new_user


@router.post(
    "/login",
    response_model=LoginResponse,
    summary="Initialize admin session",
    description="Authenticate an administrator user and set the JWT cookie",
    responses={
        200: {
            "description": "Successfull Login",
            "content": {
                "application/json": {
                    "example": "Successfull Login",
                    "user": {
                        "id": 1,
                        "email": "admin@ecommerce.com",
                        "name": "Administrador",
                        "role": "admin",
                        "is_active": True,
                        "created_at": "2024-03-12T12:50:02",
                        "updated_at": "2024-03-12T12:50:02",
                    },
                }
            },
        },
        401: {
            "description": "Invalid Credentials",
            "content": {
                "application/json": {
                    "example": {"detail": "Incorret password or email"}
                }
            },
        },
    },
)
async def login(
    credentials: LoginRequest, response: Response, db: Session = Depends(get_db)
):
    try:
        user = auth_controller.authenticate_user(
            db, email=credentials.email, password=credentials.password
        )

        token_data = {"sub": user.id, "email": user.email, "role": user.role}
        access_token = JWTHandler.create_acces_token(token_data)

        response.set_cookie(
            key="auth_token",
            value=access_token,
            httponly=True,
            secure=True,
            samesite="strict",
            max_age=60 * 60 * 24 * 7,
        )

        return LoginResponse(
            message="Successful login",
            user=user,
        )

    except InvalidCredentialsError:
        raise HTTPException(status_code=401, detail="Incorrect email or password")
    except InsufficientPermissionsError:
        raise HTTPException(status_code=403, detail="Access denied. Admins only")
    except UserDeactivatedError:
        raise HTTPException(status_code=403, detail="Account deactivated")
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")


@router.post(
    "/logout",
    summary="Closed session",
    description="Delete the authentication cookie",
    responses={
        200: {
            "description": "Successfull logout",
            "content": {
                "application/json": {"example": {"message": "Session closed correctly"}}
            },
        }
    },
)
async def logout(response: Response):
    response.delete_cookie(
        key="auth_token",
        httponly=True,
        secure=True,
        samesite="strict",
    )
    return {"message": "Session closed correctly"}


@router.get(
    "/me",
    summary="Get actual user",
    description="Returns information about the authenticated administrator",
    responses={
        200: {
            "description": "Authenticated user",
            "content": {
                "application/json": {
                    "example": {
                        "user_id": 1,
                        "email": "admin@ecommerce.com",
                        "role": "admin",
                    }
                }
            },
        },
        401: {"description": "No autenticado"},
    },
)
async def get_current_user(current_admin: dict = Depends(get_current_admin)):
    return current_admin
