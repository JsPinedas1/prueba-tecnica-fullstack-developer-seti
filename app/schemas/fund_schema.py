from pydantic import BaseModel, Field


class FundResponse(BaseModel):
  id: str = Field(..., alias = "_id")
  name: str
  category: str
  minimum_amount: int = Field(..., alias = "minimumAmount")

  model_config = {
    "populate_by_name": True
  }