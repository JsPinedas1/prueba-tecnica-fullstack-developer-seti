from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.transaction_schema import TransactionResponse
from app.services.transaction_service import TransactionService


router = APIRouter()


@router.get("/transactions/{user_id}", response_model = list[TransactionResponse])
def list_transactions_by_user(
  user_id: str,
  db: Session = Depends(get_db)
):
  transaction_service = TransactionService(db)
  transactions = transaction_service.list_by_user_id(user_id)

  return [
    TransactionResponse(
      id = str(transaction.id),
      user_id = str(transaction.user_id),
      fund_id = str(transaction.fund_id) if transaction.fund_id is not None else None,
      type = transaction.type,
      amount = int(transaction.amount),
      created_at = transaction.created_at.isoformat()
    )
    for transaction in transactions
  ]
