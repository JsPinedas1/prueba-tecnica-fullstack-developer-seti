from pydantic import BaseModel


class TransactionResponse(BaseModel):
  id: str
  user_id: str
  fund_id: str | None
  type: str
  amount: float
  created_at: str
