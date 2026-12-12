import jwt 
from pwdlib import PasswordHash
from datetime import datetime, timedelta, timezone
from app.core.config import settings
from typing import Any 


password_hash = PasswordHash.recommended()

def create_access_token(subject: str | Any) -> str:
    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    t_encode = {"exp": expire, "sub": str(subject)}
    encoded_jwt = jwt.encode(t_encode,
                            settings.SECRET_KEY,
                        algoritm=settings.ALGORITHM)
    return encoded_jwt

def hash_password(password: str) -> str:
    return password_hash.hash(password)

#password_hash.verify
def verify_password(plain_password: str, hashed_password: str) -> bool:
   return password_hash.verify(plain_password, hashed_password)


