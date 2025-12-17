from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.subscription_schema import (
  SubscribeRequest,
  LeaveFundRequest,
  SubscribeResponse,
  LeaveFundResponse,
  TransactionResponse
)
from app.core.exceptions import http_error
from app.services.subscription_service import SubscriptionService


router = APIRouter()


@router.post("/subscribe", response_model = SubscribeResponse, status_code = 201)
def subscribe(
  body: SubscribeRequest,
  db: Session = Depends(get_db)
):
  subscription_service = SubscriptionService(db)
  result = subscription_service.subscribe(
    user_id = body.user_id,
    fund_id = body.fund_id
  )

  if "transaction" not in result:
    raise http_error(400, result.get("message", "No fue posible crear la suscripción"))
  
  transaction = result["transaction"]

  return SubscribeResponse(
    message = result["message"],
    transaction = TransactionResponse(
      id = str(transaction.id),
      fund = str(transaction.fund_id),
      user = str(transaction.user_id),
      type = transaction.type,
      amount = int(transaction.amount),
      created_at = transaction.created_at.isoformat()
    )
  )



@router.post("/leaveFund", response_model = LeaveFundResponse, status_code = 200)
def leave_fund(
  body: LeaveFundRequest,
  db: Session = Depends(get_db)
):
  subscription_service = SubscriptionService(db)
  result = subscription_service.leave_fund(
    user_id = body.user_id,
    fund_id = body.fund_id
  )

  if "transaction" not in result:
    raise http_error(400, result.get("message", "No fue posible cancelar la suscripción"))

  transaction = result["transaction"]

  return LeaveFundResponse(
    message = result["message"],
    cancel_transaction = TransactionResponse(
      id = str(transaction.id),
      fund = str(transaction.fund_id),
      user = str(transaction.user_id),
      type = transaction.type,
      amount = int(transaction.amount),
      created_at = transaction.created_at.isoformat()
    )
  )
