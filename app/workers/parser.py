import json
import asyncio
import aio_pika
import httpx
from app.core.config import settings


async def main():
    connection = await aio_pika.connect_robust(settings.RABBITMQ_URL)

    async with connection:
        queue_name = "test_queue"
        channel = await connection.channel()
        queue = await channel.declare_queue(queue_name, durable=True) 

        async with httpx.AsyncClient() as client:
            async with queue.iterator() as queue_iter:
                async for message in queue_iter:
                    async with message.process():
                        task = json.loads(message.body)
                        print(task)

                        url = task["target_url"]
                        response = await client.get(url)
                        print(f"status reponse: {response.status_code}")

                        
if __name__ == "__main__":
    asyncio.run(main())







   