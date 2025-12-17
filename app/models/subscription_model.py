import uuid
from datetime import datetime
from sqlalchemy import DateTime, String, ForeignKey, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column
from app.core.database import Base


class Subscription(Base):
  __tablename__ = "subscriptions"

  __table_args__ = (
    UniqueConstraint("user_id", "fund_id", name = "uq_subscription_user_fund"),
  )

  id: Mapped[uuid.UUID] = mapped_column(
    UUID(as_uuid = True),
    primary_key = True,
    default = uuid.uuid4
  )

  user_id: Mapped[uuid.UUID] = mapped_column(
    UUID(as_uuid = True),
    ForeignKey("users.id"),
    nullable = False
  )

  fund_id: Mapped[uuid.UUID] = mapped_column(
    UUID(as_uuid = True),
    ForeignKey("funds.id"),
    nullable = False
  )

  status: Mapped[str] = mapped_column(String(20), nullable = False, default = "active")

  created_at: Mapped[datetime] = mapped_column(DateTime, nullable = False, default = datetime.utcnow)
  cancelled_at: Mapped[datetime | None] = mapped_column(DateTime, nullable = True)
