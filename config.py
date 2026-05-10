import os
from dotenv import load_dotenv

load_dotenv()

LINE_ACCESS_TOKEN = os.environ["LINE_ACCESS_TOKEN"]
LINE_USER_ID = os.environ["LINE_USER_ID"]
ANTHROPIC_API_KEY = os.environ["ANTHROPIC_API_KEY"]
STOCK_SYMBOLS = os.getenv("STOCK_SYMBOLS", "NVDA").split(",")
