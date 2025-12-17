from sqlalchemy.orm import Session
from app.repositories.fund_repository import FundRepository


class FundService:
  def __init__(
    self,
    db: Session
  ):
    self.fund_repository = FundRepository(db)

  def list_funds(self):
    return self.fund_repository.list_funds()
