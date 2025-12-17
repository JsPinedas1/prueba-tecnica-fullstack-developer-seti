import uuid
from sqlalchemy import String, Numeric
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column
from app.core.database import Base


class Fund(Base):
  __tablename__ = "funds"

  id: Mapped[uuid.UUID] = mapped_column(
    UUID(as_uuid = True),
    primary_key = True,
    default = uuid.uuid4
  )

  name: Mapped[str] = mapped_column(String(140), nullable = False)
  category: Mapped[str] = mapped_column(String(60), nullable = False)

  min_amount: Mapped[int] = mapped_column(Numeric(14, 2), nullable = False)
