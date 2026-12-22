from sqlalchemy import String, ForeignKey, BigInteger, Boolean, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.session import Base 
from decimal import Decimal

class User(Base):
    __tablename__ = "user"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String(255))
    telegram_chat_id: Mapped[str] = mapped_column(BigInteger, unique=True, nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    rules: Mapped[list["TrackingRule"]] = relationship(back_populates="user")

class TrackingRule(Base):
    __tablename__ = "tracking"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id", ondelete="CASCADE"))
    target_url: Mapped[str] = mapped_column(String(500)) 
    condition_type: Mapped[str] = mapped_column(String(50))
    target_value: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    user: Mapped[User] = relationship(back_populates="rules")   
    css_selector: Mapped[str | None] = mapped_column(String(300), nullable=True)
