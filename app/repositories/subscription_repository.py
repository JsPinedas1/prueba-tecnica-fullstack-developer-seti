import uuid
from datetime import datetime
from sqlalchemy.orm import Session
from app.models.subscription_model import Subscription

from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from app.core.exceptions import http_error


class SubscriptionRepository:
  def __init__(
    self,
    db: Session
  ):
    self.db = db

  def get_active_subscription(
    self,
    user_id: uuid.UUID,
    fund_id: uuid.UUID
  ) -> Subscription | None:
    return (
      self.db.query(Subscription)
      .filter(
        Subscription.user_id == user_id,
        Subscription.fund_id == fund_id,
        Subscription.status == "active"
      )
      .first()
    )

  def create_subscription(
    self,
    user_id: uuid.UUID,
    fund_id: uuid.UUID
  ) -> Subscription:
    subscription = Subscription(
      user_id = user_id,
      fund_id = fund_id,
      status = "active"
    )

    self.db.add(subscription)
    try:
      self.db.commit()
    except IntegrityError:
      self.db.rollback()
      raise http_error(409, "El usuario ya se encuentra suscrito a este fondo")
    except SQLAlchemyError:
      self.db.rollback()
      raise http_error(500, "Error al crear la suscripción")
    self.db.refresh(subscription)
    return subscription

  def cancel_subscription(
    self,
    subscription: Subscription
  ) -> Subscription:
    subscription.status = "cancelled"
    subscription.cancelled_at = datetime.utcnow()

    self.db.add(subscription)
    try:
      self.db.commit()
    except IntegrityError:
      self.db.rollback()
      raise http_error(409, "No fue posible cancelar la suscripción")
    except SQLAlchemyError:
      self.db.rollback()
      raise http_error(500, "Error al cancelar la suscripción")
    self.db.refresh(subscription)
    return subscription
