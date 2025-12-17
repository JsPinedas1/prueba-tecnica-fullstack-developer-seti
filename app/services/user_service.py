from sqlalchemy.orm import Session
from app.repositories.user_repository import UserRepository


class UserService:
  def __init__(
    self,
    db: Session
  ):
    self.user_repository = UserRepository(db)

  def list_users(self):
    return self.user_repository.list_users()
