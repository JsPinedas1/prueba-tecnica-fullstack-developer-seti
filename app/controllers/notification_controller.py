from fastapi import APIRouter
from app.schemas.notification_schema import SendNotificationRequest, SimpleMessageResponse
from app.services.notification_service import NotificationService


router = APIRouter()


@router.post("/sendNotification", response_model = SimpleMessageResponse)
def send_notification(
  body: SendNotificationRequest
) -> SimpleMessageResponse:
  notification_service = NotificationService()
  notification_service.send_notification(
    notification_type = body.type,
    message = body.message,
    user_email = body.user_email,
    user_phone = body.user_phone
  )

  return SimpleMessageResponse(
    message = "Notificación enviada"
  )
