from app.core.config import settings
from app.core.constants import SNS_TYPE_EMAIL, SNS_TYPE_SMS
from app.core.exceptions import http_error
from app.integrations.sns_client import SnsClient


class NotificationService:
  def __init__(self):
    self.sns_client = SnsClient(
      region_name = settings.aws_region
    )

  def send_notification(
    self,
    notification_type: str,
    message: str,
    user_email: str | None = None,
    user_phone: str | None = None
  ) -> dict:
    if notification_type == SNS_TYPE_EMAIL:
      if user_email is None:
        raise http_error(400, "userEmail es requerido para email")

      if settings.sns_topic_email_arn is None:
        return {
          "message_id": "local-email-not-sent"
        }

      message_id = self.sns_client.publish_to_topic(
        topic_arn = settings.sns_topic_email_arn,
        message = message,
        subject = "Notificación"
      )
      return {
        "message_id": message_id
      }

    if notification_type == SNS_TYPE_SMS:
      if user_phone is None:
        raise http_error(400, "userPhone es requerido para sms")

      try:
        message_id = self.sns_client.publish_sms(
          phone_number = user_phone,
          message = message
        )
        return {
          "message_id": message_id
        }
      except Exception:
        return {
          "message_id": "local-sms-not-sent"
        }

    raise http_error(400, "type debe ser 'email' o 'sms'")
