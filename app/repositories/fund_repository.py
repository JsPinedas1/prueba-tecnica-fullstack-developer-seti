import uuid
from sqlalchemy.orm import Session
from app.models.fund_model import Fund


class FundRepository:
  def __init__(
    self,
    db: Session
  ):
    self.db = db

  def list_funds(self) -> list[Fund]:
    return self.db.query(Fund).all()

  def get_by_id(
    self,
    fund_id: uuid.UUID
  ) -> Fund | None:
    return self.db.query(Fund).filter(Fund.id == fund_id).first()
