import json
import asyncio
import aio_pika
import httpx
from app.core.config import settings
from bs4 import BeautifulSoup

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
                        print(f"status response: {response.status_code}")
                        soup = BeautifulSoup(response.text, "html.parser")
                        element = soup.select_one(task["css_selector"])
                        if element:
                            print(element.get_text(strip=True))
                        else:
                            print("element not found")
                        
if __name__ == "__main__":
    asyncio.run(main())




