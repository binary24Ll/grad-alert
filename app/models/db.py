from sqlalchemy import String, ForeignKey, BigInteger
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.session import Base 

class User(Base):
    __tablename__ = "user"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String(255))
    telegram_chat_id: Mapped[int | None] = mapped_column(BigInteger, unique=True, nullable=True)
    is_activate: Mapped[bool] = mapped_column(default=True)
    rules: Mapped[list["TrackingRule"]] = relationship(back_populates="user")

class TrackingRule(Base):
    __tablename__ = "tracking"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id", ondelete="CASCADE"))
    target_url: Mapped[str] = mapped_column(String(500)) 
    condition_type: Mapped[str] = mapped_column(String(50))
    target_value: Mapped[str] = mapped_column(String(255))
    is_activate: Mapped[bool] = mapped_column(default=True)
    user: Mapped["User"] = relationship(back_populates="rules")