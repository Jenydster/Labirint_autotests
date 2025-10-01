import allure

@allure.feature("API: Поиск")
@allure.story("TC-API-SEARCH-02: Успешный поиск книги по названию (латиница)")
def test_search_by_title_latin(api_session):
    url = "https://www.labirint.ru/search/Potter/?stype=0"

    with allure.step("Отправляем GET-запрос на поиск по названию 'Potter'"):
        response = api_session.get(url)

    with allure.step("Проверяем, что статус-код равен 200"):
        assert response.status_code == 200

    with allure.step("Проверяем, что в ответе содержится 'Harry Potter'"):
        assert "Harry Potter" in response.text or "Гарри Поттер" in response.text
