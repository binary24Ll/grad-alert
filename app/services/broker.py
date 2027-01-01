from faststream.rabbit import Channel, RabbitBroker, RabbitQueue
from pydantic import BaseModel
from app.core.config import settings

broker = RabbitBroker(
    settings.RABBITMQ_URL,
    default_channel=Channel(prefetch_count=10),
)
rule_queue = RabbitQueue(settings.RULE_CHECK_QUEUE, durable=True)


class RuleCheckMessage(BaseModel):
    rule_id: int 



