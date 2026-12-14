import asyncio
import aio_pika 
from app.core.config import settings 


async def send_msg():
    queue_name = "test_queue"

    connection = await aio_pika.connect_robust(settings.RABBITMQ_URL)

    async with connection:        
        channel = await connection.channel()

        queue = await channel.declare_queue(queue_name, durable=True) 

        await channel.default_exchange.publish(
            aio_pika.Message(body=b"hello"),
            routing_key=queue_name
        )



        
        












