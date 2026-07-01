import logging
import os

import dotenv # type: ignore
from binance.client import Client # type: ignore

dotenv.load_dotenv()


class BinanceClient:

    def __init__(self):

        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")

        self.client = Client(
            api_key,
            api_secret,
            testnet=True
        )

        self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

        logging.info("Binance Futures Testnet client initialized")

    def futures_client(self):
        return self.client