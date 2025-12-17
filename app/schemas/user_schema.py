from pydantic import BaseModel, Field


class UserListResponse(BaseModel):
  id: str = Field(..., alias = "_id")
  email: str
  balance: int
  name: str
  creation_date: str = Field(..., alias = "creationDate")

  model_config = {
    "populate_by_name": True
  }
