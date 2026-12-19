import os
import psycopg
from dotenv import load_dotenv

load_dotenv()
url = os.getenv("DATABASE_URL")
print("URL found:", bool(url))
conn = psycopg.connect(url)
print("OK")