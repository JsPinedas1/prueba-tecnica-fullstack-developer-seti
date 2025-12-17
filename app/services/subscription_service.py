import uuid
from sqlalchemy.orm import Session
from app.core.exceptions import http_error
from app.core.constants import (
  ERROR_USER_NOT_FOUND,
  ERROR_FUND_NOT_FOUND,
  ERROR_INSUFFICIENT_BALANCE,
  ERROR_NO_ACTIVE_SUBSCRIPTION,
  TRANSACTION_TYPE_SUBSCRIBE,
  TRANSACTION_TYPE_LEAVE_FUND
)
from app.repositories.user_repository import UserRepository
from app.repositories.fund_repository import FundRepository
from app.repositories.subscription_repository import SubscriptionRepository
from app.repositories.transaction_repository import TransactionRepository


class SubscriptionService:
  def __init__(
    self,
    db: Session
  ):
    self.user_repository = UserRepository(db)
    self.fund_repository = FundRepository(db)
    self.subscription_repository = SubscriptionRepository(db)
    self.transaction_repository = TransactionRepository(db)

  def subscribe(
    self,
    user_id: str,
    fund_id: str
  ) -> dict:
    user_uuid = uuid.UUID(user_id)
    fund_uuid = uuid.UUID(fund_id)

    user = self.user_repository.get_by_id(user_uuid)
    if user is None:
      raise http_error(404, ERROR_USER_NOT_FOUND)

    fund = self.fund_repository.get_by_id(fund_uuid)
    if fund is None:
      raise http_error(404, ERROR_FUND_NOT_FOUND)

    user_balance = int(user.balance)
    fund_min_amount = int(fund.min_amount)

    if user_balance < fund_min_amount:
      raise http_error(400, ERROR_INSUFFICIENT_BALANCE.format(fund = fund.name))

    active_subscription = self.subscription_repository.get_active_subscription(
      user_id = user_uuid,
      fund_id = fund_uuid
    )

    if active_subscription is not None:
      return {
        "message": "El usuario ya se encuentra suscrito a este fondo"
      }

    invested_amount = user_balance
    user.balance = 0
    self.user_repository.save(user)

    self.subscription_repository.create_subscription(
      user_id = user_uuid,
      fund_id = fund_uuid
    )

    self.transaction_repository.create_transaction(
      user_id = user_uuid,
      fund_id = fund_uuid,
      transaction_type = TRANSACTION_TYPE_SUBSCRIBE,
      amount = invested_amount
    )

    transaction = self.transaction_repository.create_transaction(
      user_id = user_uuid,
      fund_id = fund_uuid,
      transaction_type = TRANSACTION_TYPE_SUBSCRIBE,
      amount = invested_amount
    )

    return {
      "message": f"Se ha suscrito exitosamente al fondo {fund.name}",
      "transaction": transaction
    }

  def leave_fund(
    self,
    user_id: str,
    fund_id: str
  ) -> dict:
    user_uuid = uuid.UUID(user_id)
    fund_uuid = uuid.UUID(fund_id)

    user = self.user_repository.get_by_id(user_uuid)
    if user is None:
      raise http_error(404, ERROR_USER_NOT_FOUND)

    fund = self.fund_repository.get_by_id(fund_uuid)
    if fund is None:
      raise http_error(404, ERROR_FUND_NOT_FOUND)

    active_subscription = self.subscription_repository.get_active_subscription(
      user_id = user_uuid,
      fund_id = fund_uuid
    )

    if active_subscription is None:
      raise http_error(400, ERROR_NO_ACTIVE_SUBSCRIPTION)

    amount_to_return = self.transaction_repository.get_latest_subscribe_amount(
      user_id = user_uuid,
      fund_id = fund_uuid
    )

    if amount_to_return is None:
      amount_to_return = 0

    user.balance = int(user.balance) + int(amount_to_return)
    self.user_repository.save(user)

    self.subscription_repository.cancel_subscription(active_subscription)

    self.transaction_repository.create_transaction(
      user_id = user_uuid,
      fund_id = fund_uuid,
      transaction_type = TRANSACTION_TYPE_LEAVE_FUND,
      amount = int(amount_to_return)
    )

    transaction = self.transaction_repository.create_transaction(
      user_id = user_uuid,
      fund_id = fund_uuid,
      transaction_type = TRANSACTION_TYPE_LEAVE_FUND,
      amount = int(amount_to_return)
    )

    return {
      "message": "Cancelación exitosa",
      "transaction": transaction
    }
