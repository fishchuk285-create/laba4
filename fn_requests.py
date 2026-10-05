import requests

def check_website_status(url: str) -> int:
    """Перевіряє HTTP статус-код вказаного сайту."""
    response = requests.get(url, timeout=5)
    return response.status_code