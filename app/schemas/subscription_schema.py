from pydantic import BaseModel, Field


class SubscribeRequest(BaseModel):
  user_id: str = Field(..., alias = "userId")
  fund_id: str = Field(..., alias = "fundId")

  model_config = {
    "populate_by_name": True
  }


class LeaveFundRequest(BaseModel):
  user_id: str = Field(..., alias = "userId")
  fund_id: str = Field(..., alias = "fundId")

  model_config = {
    "populate_by_name": True
  }


class TransactionResponse(BaseModel):
  id: str = Field(..., alias = "_id")
  fund: str
  user: str
  type: str
  amount: int
  created_at: str = Field(..., alias = "createdAt")

  model_config = {
    "populate_by_name": True
  }


class SubscribeResponse(BaseModel):
  message: str
  transaction: TransactionResponse


class LeaveFundResponse(BaseModel):
  message: str
  cancel_transaction: TransactionResponse = Field(..., alias = "cancelTransaction")

  model_config = {
    "populate_by_name": True
  }