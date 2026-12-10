from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase 
from app.core.config import settings 

engine = create_async_engine(settings.DATABASE_URL)

class Base(DeclarativeBase):
    pass 

Session = async_sessionmaker(engine, expire_on_commit=False)

async def get_db():
    async with Session() as session:
        yield session