# settings.py
BASE_URL = "https://www.labirint.ru"

HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Referer": BASE_URL
}

TEST_DATA = {
    "search_terms": {
        "cyrillic": "Гарри Поттер",
        "latin": "Harry Potter",
        "numeric": "1984",
        "symbols": "!@#$%",
        "emoji": "📚Книга_с_эмодзи_😊",
        "long_query": "ГарриПоттер" * 100
    }
}
