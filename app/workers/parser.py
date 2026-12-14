import json
import asyncio
import aio_pika
from app.core.config import settings


async def main():
    connection = await aio_pika.connect_robust(settings.RABBITMQ_URL)

    async with connection:
        queue_name = "test_queue"

        channel = await connection.channel()

        queue = await channel.declare_queue(queue_name, durable=True) 

        async with queue.iterator() as queue_iter:
            async for message in queue_iter:
                async with message.process():
                    t = json.loads(message.body) # bytes -> string -> dictionary    
                    print(t)


if __name__ == "__main__":
    asyncio.run(main())