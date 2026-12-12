from fastapi import Depends, HTTPException
import jwt
from jwt.exceptions import InvalidTokenError
from sqlalchemy import select 
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.config import settings 
from app.db.session import get_db
from app.models.db import User 
from fastapi.security import OAuth2PasswordBearer

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

async def get_current_user(token: str = Depends(oauth2_scheme), db: AsyncSession = Depends(get_db)) -> User:
    credential_exception = HTTPException (
        status_code=401, 
        detail="Could not validate credintial"
    )
    try: 
        p = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        user_id = p.get("sub")
        if user_id in None:
            raise credential_exception
    except InvalidTokenError:
        raise credential_exception

    r = await db.execute(select(User).where(User.id == int(user_id)))
    user = r.scalar_one_or_none()
    if user is None:
        raise credential_exception

    return user 













