from datetime import datetime, timedelta, timezone
from typing import Optional
import jwt
from fastapi import HTTPException, status, Request, Depends
from fastapi.security import APIKeyCookie
from app.config import settings
from app.models.user import User

cookie_scheme = APIKeyCookie(name="auth_token")

class JWTHandler:

    SECRET_KEY = settings.JWT_SECRET_KEY
    ALGORITHM = "HS256"
    ACCES_TOKEN_EXPIRES_MINUTES = settings.JWT_EXPIRE_MINUTES

    @classmethod
    def create_acces_token(
        cls, data: dict, expires_delta: Optional[timedelta] = None
    ) -> str:
        
        to_encode = data.copy()

        if expires_delta:
            expire = datetime.now(timezone.utc) + expires_delta
        else:
            expire = datetime.now(timezone.utc) + timedelta(
                minutes=cls.ACCES_TOKEN_EXPIRES_MINUTES
            )
        user_id = to_encode.get("user_id") or to_encode.get("sub")

        to_encode.update(
            {
                "sub": str(user_id),
                "exp": expire,
                "iat": datetime.now(timezone.utc),
                "type": "access",
            }
        )

        encoded_jwt = jwt.encode(to_encode, cls.SECRET_KEY, algorithm=cls.ALGORITHM)

        return encoded_jwt

    @classmethod
    def decode_token(cls, token: str) -> dict:
        
        try:
            payload = jwt.decode(token, cls.SECRET_KEY, algorithms=[cls.ALGORITHM])
            return payload

        except jwt.ExpiredSignatureError:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token has expired",
                headers={"WWW-Authenticate": "Bearer"},
            )
        except jwt.InvalidTokenError:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid Token",
                headers={"WWW-Authenticate": "Bearer"},
            )


def get_token_from_cookie(request: Request) -> Optional[str]:

    return request.cookies.get("auth_token")


async def get_current_admin(request: Request, token: str = Depends(cookie_scheme)) -> dict:

    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not Autenticated, please sign up",
            headers={"WWW-Authenticate": "Bearer"},
        )

    payload = JWTHandler.decode_token(token)
    print(f"DEBUG PAYLOAD: {payload}")

    if payload.get("role") not in ["admin", "superadmin"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Acces denied, admin or superadmin role required",
        )

    return {
        "sub": payload.get("sub") or payload.get("user_id"),
        "email": payload.get("email"),
        "role": payload.get("role"),
    }
