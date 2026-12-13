from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select 
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.security import create_access_token, hash_password, verify_password
from app.db.session import get_db
from app.schemas.user import Token, UserCreate, UserRead
from app.models.db import User


router = APIRouter(prefix="/auth", tags={"auth"})


@router.post("/register", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def register_(user_in: UserCreate, db: AsyncSession = Depends(get_db)):
    expir_user = (await db.execute(select(User).where(User.email == user_in.email))).scalar_one_or_none()
    if expir_user:
       raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, 
       detail="email already registered") 

    new_user = User ( 
        email=user_in.email,
        hashed_password=hash_password(user_in.password),
    )    
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    return new_user

@router.post("/login", response_model=Token)
async def log(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: AsyncSession = Depends(get_db),
):                                                         #OAuth2PasswordRequestForm
    user = (await db.execute(select(User).where(User.email == form_data.username))).scalar_one_or_none()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException (
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )
    
    access_token = create_access_token(user.id)
    return Token(access_token=access_token) 