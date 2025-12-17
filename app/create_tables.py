from app.core.database import Base, engine
from app.models.user_model import User
from app.models.fund_model import Fund
from app.models.subscription_model import Subscription
from app.models.transaction_model import Transaction


def create_tables():
  Base.metadata.create_all(bind = engine)


if __name__ == "__main__":
  create_tables()
