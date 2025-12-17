from fastapi import APIRouter
from app.controllers.fund_controller import router as fund_router
from app.controllers.user_controller import router as user_router
from app.controllers.subscription_controller import router as subscription_router
from app.controllers.notification_controller import router as notification_router
from app.controllers.transaction_controller import router as transaction_router


router = APIRouter(prefix = "/v1")

router.include_router(fund_router)
router.include_router(user_router)
router.include_router(subscription_router)
router.include_router(notification_router)
router.include_router(transaction_router)
