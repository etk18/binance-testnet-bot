# bot/client.py 
from binance.client import Client
from bot.logging_config import logger

def get_binance_client(api_key: str, api_secret: str) -> Client:
    try:
        # Initializing with testnet=True automatically routes to the testnet URL
        client = Client(api_key, api_secret, testnet=True)
        logger.info("Successfully initialized Binance Testnet client.")
        return client
    except Exception as e:
        logger.error(f"Failed to initialize client: {e}")
        raise