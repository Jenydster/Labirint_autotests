import allure

@allure.feature("API: Поиск")
@allure.story("TC-API-SEARCH-01: Успешный поиск книги по названию (кириллица)")
def test_search_by_title_cyrillic(api_session):
    url = "https://www.labirint.ru/search/Поттер/?stype=0"

    with allure.step("Отправляем GET-запрос на поиск по названию 'Поттер'"):
        response = api_session.get(url)

    with allure.step("Проверяем, что статус-код равен 200"):
        assert response.status_code == 200

    with allure.step("Проверяем, что в ответе содержится 'Гарри Поттер'"):
        assert "Гарри Поттер" in response.text
