from bs4 import BeautifulSoup

def extract_title_from_html(html_code: str) -> str:
    """Витягує заголовок <title> з HTML-коду."""
    soup = BeautifulSoup(html_code, 'html.parser')
    return soup.title.string if soup.title else "Заголовок не знайдено"