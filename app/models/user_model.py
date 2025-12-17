import uuid
from datetime import datetime
from sqlalchemy import String, Numeric, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column
from app.core.database import Base


class User(Base):
  __tablename__ = "users"

  id: Mapped[uuid.UUID] = mapped_column(
    UUID(as_uuid = True),
    primary_key = True,
    default = uuid.uuid4
  )

  name: Mapped[str] = mapped_column(String(120), nullable = False)
  email: Mapped[str] = mapped_column(String(180), nullable = False, unique = True)
  phone: Mapped[str] = mapped_column(String(30), nullable = False, unique = True)

  balance: Mapped[float] = mapped_column(Numeric(14, 2), nullable = False, default = 0)

  creation_date: Mapped[datetime] = mapped_column(
    DateTime,
    nullable = False,
    default = datetime.utcnow
  )
