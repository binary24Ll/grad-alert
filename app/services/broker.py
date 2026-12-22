from faststream.rabbit import RabbitBroker, RabbiQueue
from pydantic import BaseModel
from app.core.config import settings


broker = RabbitBroker(settings.RABBITMQ_URL, max_consumers=10)
rule_queue = RabbiQueue(settings.RULE_CHECK_QUEUE, durable=True)


class RuleCheckMessage(BaseModel):
    rule_id: int 
    





