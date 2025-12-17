from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.fund_schema import FundResponse
from app.services.fund_service import FundService


router = APIRouter()


@router.get("/funds", response_model = list[FundResponse])
def list_funds(
  db: Session = Depends(get_db)
):
  fund_service = FundService(db)
  funds = fund_service.list_funds()

  return [
    FundResponse(
      id = str(fund.id),
      category = fund.category,
      minimum_amount = int(fund.min_amount),
      name = fund.name
    )
    for fund in funds
  ]
