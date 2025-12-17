import uuid
from sqlalchemy.orm import Session
from app.repositories.transaction_repository import TransactionRepository


class TransactionService:
  def __init__(
    self,
    db: Session
  ):
    self.transaction_repository = TransactionRepository(db)

  def list_by_user_id(
    self,
    user_id: str
  ):
    user_uuid = uuid.UUID(user_id)
    return self.transaction_repository.list_by_user_id(user_uuid)
