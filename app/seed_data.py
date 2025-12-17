from app.core.database import SessionLocal
from app.models.user_model import User
from app.models.fund_model import Fund


def seed_data():
  db = SessionLocal()

  try:
    existing_users = db.query(User).count()
    existing_funds = db.query(Fund).count()

    if existing_users == 0:
      users = [
        User(
          name = "Ana Gomez",
          email = "ana.gomez@test.com",
          phone = "+573001112233",
          balance = 500000
        ),
        User(
          name = "Juan Perez",
          email = "juan.perez@test.com",
          phone = "+573004445566",
          balance = 100000
        )
      ]

      db.add_all(users)
      db.commit()

    if existing_funds == 0:
      funds = [
        Fund(
          name = "Fondo Conservador",
          category = "CONSERVADOR",
          min_amount = 100000
        ),
        Fund(
          name = "Fondo Moderado",
          category = "MODERADO",
          min_amount = 250000
        )
      ]

      db.add_all(funds)
      db.commit()

  finally:
    db.close()


if __name__ == "__main__":
  seed_data()
