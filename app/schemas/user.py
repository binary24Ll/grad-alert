from pydantic import BaseModel, EmailStr, Field, ConfigDict 

class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)

class UserRead(BaseModel):
    id: int 
    email: EmailStr
    is_active: bool 

    model_config = ConfigDict(from_attributes=True)    

class Token(BaseModel):
    acces_token: str 
    token_type: str = "bearer"

    