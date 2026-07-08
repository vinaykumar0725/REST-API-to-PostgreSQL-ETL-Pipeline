import requests
from config.settings import API_URL


def fetch_products():
    response = requests.get(API_URL, timeout=20)
    response.raise_for_status()
    data = response.json()
    if not isinstance(data, list):
        raise ValueError("API response was not a list")
    return data
