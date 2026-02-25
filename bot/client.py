from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from dotenv import load_dotenv
import os
import logging
import time

load_dotenv()
logger = logging.getLogger(__name__)

class BinanceFuturesClient:
    def __init__(self):
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")

        if not api_key or not api_secret:
            raise ValueError("API credentials not found in .env file.")

        self.client = Client(api_key, api_secret)
        self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

        self._exchange_info = None

    def get_exchange_info(self):
        if not self._exchange_info:
            logger.info("Fetching exchange info...")
            self._exchange_info = self.client.futures_exchange_info()
        return self._exchange_info

    def create_order(self, retries=3, **params):
        attempt = 0
        while attempt < retries:
            try:
                logger.info(f"Order Request: {params}")
                response = self.client.futures_create_order(**params)
                logger.info(f"Order Response: {response}")
                return response
            except (BinanceAPIException, BinanceRequestException) as e:
                logger.error(f"API Error (attempt {attempt+1}): {e}")
                print("BINANCE ERROR:", e)
                raise
            except Exception as e:
                logger.error(f"Unexpected error: {e}")
                raise

        raise Exception("Order failed after retries.")