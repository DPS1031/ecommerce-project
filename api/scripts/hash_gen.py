# Python script para generar hash bcrypt
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
password = "David123"
hashed = pwd_context.hash(password)
print(hashed)