from fastapi import FastAPI
from app.core.config import settings
from app.routes.v1 import router as v1_router


app = FastAPI(
  title = settings.app_name
)

app.include_router(v1_router)
