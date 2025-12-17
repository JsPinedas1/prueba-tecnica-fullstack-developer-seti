from pydantic import BaseModel, Field


class SendNotificationRequest(BaseModel):
  type: str
  message: str
  user_email: str | None = Field(default = None, alias = "userEmail")
  user_phone: str | None = Field(default = None, alias = "userPhone")

  model_config = {
    "populate_by_name": True
  }


class SimpleMessageResponse(BaseModel):
  message: str
