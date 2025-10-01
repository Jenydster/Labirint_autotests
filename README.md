## 📚 Labirint Autotests

### 🧩 Описание проекта

Автоматизированные UI и API тесты для [Labirint.ru](https://www.labirint.ru) — крупнейшего книжного интернет-магазина России.  
Проект покрывает ключевые пользовательские сценарии: поиск книг, поведение форм, обработку запросов, а также проверку устойчивости интерфейса и API при граничных значениях.

---

### 🏗 Структура проекта

labirint-autotests/
│
├── test/                             # Тесты
│   ├── test_api/                     # API-тесты
│   │   ├── test_search_empty_query.py              # TC-API-SEARCH-05: Пустой запрос
│   │   ├── test_search_long_query.py               # TC-API-SEARCH-08: Длинный запрос
│   │   ├── test_search_valid_query.py              # TC-API-SEARCH-01: Поиск по названию
│   │   ├── test_search_special_characters.py       # TC-API-SEARCH-06: Символы и эмодзи
│   │   ├── test_search_unsupported_method.py       # TC-API-SEARCH-09: Метод PUT вместо GET
│   │
│   └── test_ui/                      # UI-тесты
│       ├── test_search_button_disabled_on_empty_input.py   # NF-UI-011: Кнопка неактивна при пустом поле
│       ├── test_search_field_hover_effect.py               # NF-UI-012: Ховер на поле поиска
│       ├── test_search_by_enter.py                         # NF-UI-013: Поиск по Enter
│       ├── test_logo_click_redirects_home.py               # NF-UI-014: Клик по логотипу
│       ├── test_homepage_opened_after_logo_click.py        # NF-UI-015: Проверка URL после клика
│
├── pages/                          # Page Object модели
│   └── search_page.py              # Элементы и методы страницы поиска
│
├── conftest.py                     # Фикстуры и настройки браузера
├── requirements.txt                # Зависимости проекта
└── README.md                       # Описание проекта


---

### 🚀 Как запустить тесты

#### 1. Установите зависимости

```bash
pip install -r requirements.txt
```

#### 2. Запуск API-тестов

```bash
pytest test/test_api --alluredir=reports
```

#### 3. Запуск UI-тестов (с браузером)

```bash
pytest test/test_ui --alluredir=reports
```

#### 4. Просмотр отчёта Allure

```bash
allure serve reports
```

💡 Убедитесь, что установлен [Java](https://www.oracle.com/java/technologies/javase-downloads.html) и [Allure CLI](https://docs.qameta.io/allure/)

---

### 🔗 Финальный проект

👉 [Ссылка на репозиторий](https://github.com/Jenydster/Labirint_autotests)  
