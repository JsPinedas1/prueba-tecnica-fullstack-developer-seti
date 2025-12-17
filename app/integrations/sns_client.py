import boto3


class SnsClient:
  def __init__(
    self,
    region_name: str
  ):
    self.client = boto3.client(
      "sns",
      region_name = region_name
    )

  def publish_to_topic(
    self,
    topic_arn: str,
    message: str,
    subject: str | None = None
  ) -> str:
    payload = {
      "TopicArn": topic_arn,
      "Message": message
    }

    if subject is not None:
      payload["Subject"] = subject

    response = self.client.publish(**payload)
    return str(response.get("MessageId", ""))

  def publish_sms(
    self,
    phone_number: str,
    message: str
  ) -> str:
    response = self.client.publish(
      PhoneNumber = phone_number,
      Message = message
    )
    return str(response.get("MessageId", ""))
