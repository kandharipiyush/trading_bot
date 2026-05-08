try:
	# Preferred import (python-binance)
	from binance.client import Client  # type: ignore
except Exception:
	# Fallback: some installs expose Client at package root
	try:
		from binance import Client  # type: ignore
	except Exception:
		raise ImportError(
			"Could not import Binance Client. Install the 'python-binance' package: pip install python-binance"
		)
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("API_KEY")
api_secret = os.getenv("API_SECRET")

client = Client(api_key, api_secret)

# Binance Futures Testnet URL
client.FUTURES_URL = 'https://testnet.binancefuture.com/fapi'