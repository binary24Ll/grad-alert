import asyncio 
from app.services.broker import send_msg


if __name__ == "__main__":
    asyncio.run(send_msg())