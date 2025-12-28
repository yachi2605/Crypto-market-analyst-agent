import os
import json
import requests
from dotenv import load_dotenv
from newsapi import NewsApiClient

# Load environment variables from .env
load_dotenv()

FREECRYPTO_TOKEN = os.getenv("FREECRYPTO_TOKEN")
NEWSAPI_KEY = os.getenv("NEWSAPI_KEY")

if not FREECRYPTO_TOKEN:
    raise ValueError("Missing FREECRYPTO_TOKEN in your .env file.")
if not NEWSAPI_KEY:
    raise ValueError("Missing NEWSAPI_KEY in your .env file.")

# -----------------------------
# 1) FreeCryptoAPI - getCryptoList
# -----------------------------
headers = {"Authorization": f"Bearer {FREECRYPTO_TOKEN}"}

crypto_list_url = "https://api.freecryptoapi.com/v1/getCryptoList"

print("\n==============================")
print("1) FreeCryptoAPI - getCryptoList")
print("==============================")

resp = requests.get(crypto_list_url, headers=headers, timeout=30)
print("Status:", resp.status_code)

try:
    data = resp.json()
except Exception:
    print("Raw response (not JSON):")
    print(resp.text)
    raise

print(json.dumps(data, indent=2)[:4000])  # limit print to avoid huge spam


# -----------------------------
# 2) FreeCryptoAPI - getData (BTC)
# -----------------------------
get_data_url = "https://api.freecryptoapi.com/v1/getData"
params = {"symbol": "BTC"}

print("\n==============================")
print("2) FreeCryptoAPI - getData (BTC)")
print("==============================")

resp = requests.get(get_data_url, headers=headers, params=params, timeout=30)
print("Status:", resp.status_code)

try:
    data = resp.json()
except Exception:
    print("Raw response (not JSON):")
    print(resp.text)
    raise

print(json.dumps(data, indent=2)[:4000])


# -----------------------------
# 3) NewsAPI - get_everything (bitcoin)
# -----------------------------
print("\n==============================")
print("3) NewsAPI - get_everything (bitcoin)")
print("==============================")

newsapi = NewsApiClient(api_key=NEWSAPI_KEY)

news = newsapi.get_everything(
    q="bitcoin",
    language="en",
    sort_by="relevancy",
    page=1,
)

# Print a compact view (better than dumping everything)
print("Status:", news.get("status"))
print("Total results:", news.get("totalResults"))
articles = news.get("articles", [])

print("\nTop articles (first 5):")
for i, a in enumerate(articles[:5], start=1):
    print(f"\n{i}. {a.get('title')}")
    print(f"   Source: {a.get('source', {}).get('name')}")
    print(f"   Published: {a.get('publishedAt')}")
    print(f"   URL: {a.get('url')}")

print("\n✅ If you see valid outputs above for all 3 sections, your APIs are working.")