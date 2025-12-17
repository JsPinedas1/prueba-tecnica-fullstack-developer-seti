from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.user_schema import UserListResponse
from app.services.user_service import UserService


router = APIRouter()


@router.get("/users", response_model = list[UserListResponse])
def list_users(
  db: Session = Depends(get_db)
):
  user_service = UserService(db)
  users = user_service.list_users()

  return [
    UserListResponse(
      id = str(user.id),
      email = user.email,
      balance = int(user.balance),
      name = user.name,
      creation_date = user.creation_date.isoformat()
    )
    for user in users
  ]
