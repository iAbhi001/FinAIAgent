import requests
from config.settings import settings

def fetch_alpha_vantage_backup(ticker: str) -> dict:
    if not settings.ALPHA_VANTAGE_API_KEY:
        return {"error": "No backup API configuration credential found."}
        
    url = f"https://www.alphavantage.co/query?function=INCOME_STATEMENT&symbol={ticker}&apikey={settings.ALPHA_VANTAGE_API_KEY}"
    response = requests.get(url, timeout=10)
    if response.status_code == 200:
        return response.json()
    return {"error": "Network boundary exception on fallback data asset API."}