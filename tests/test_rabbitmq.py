import json
import asyncio 
from app.services.broker import send_msg


test = {
    "rule_id": "hello RabbitMQ",
    "url": "ok",
    "target_value": 2,
    "condition_type": 22,
}



if __name__ == "__main__":
    asyncio.run(send_msg(test))