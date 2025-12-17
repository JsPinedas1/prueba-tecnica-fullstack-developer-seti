import uuid
from sqlalchemy.orm import Session
from sqlalchemy import desc
from app.models.transaction_model import Transaction


class TransactionRepository:
  def __init__(
    self,
    db: Session
  ):
    self.db = db

  def create_transaction(
    self,
    user_id: uuid.UUID,
    fund_id: uuid.UUID | None,
    transaction_type: str,
    amount: float
  ) -> Transaction:
    transaction = Transaction(
      user_id = user_id,
      fund_id = fund_id,
      type = transaction_type,
      amount = amount
    )

    self.db.add(transaction)
    self.db.commit()
    self.db.refresh(transaction)
    return transaction

  def list_by_user_id(
    self,
    user_id: uuid.UUID
  ) -> list[Transaction]:
    return (
      self.db.query(Transaction)
      .filter(Transaction.user_id == user_id)
      .order_by(desc(Transaction.created_at))
      .all()
    )

  def get_latest_subscribe_amount(
    self,
    user_id: uuid.UUID,
    fund_id: uuid.UUID
  ) -> float | None:
    transaction = (
      self.db.query(Transaction)
      .filter(
        Transaction.user_id == user_id,
        Transaction.fund_id == fund_id,
        Transaction.type == "subscribe"
      )
      .order_by(desc(Transaction.created_at))
      .first()
    )

    if transaction is None:
      return None

    return int(transaction.amount)
