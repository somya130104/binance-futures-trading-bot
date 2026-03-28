from binance.client import Client
from binance.exceptions import BinanceAPIException

class BinanceTestnetClient:
    def __init__(self, api_key, api_secret):
        # Initialize client for Testnet URL
        self.client = Client(api_key, api_secret, testnet=True)
        # Testnet futures endpoint might need explicit API URL assignment depending on python-binance version
        # but passing testnet=True handles most cases.
        self.client.FUTURES_URL = 'https://testnet.binancefuture.com/fapi'
        
    def test_connection(self):
        try:
            self.client.futures_account()
            return True
        except Exception as e:
            raise ConnectionError(f"Failed to connect to Testnet: {e}")
