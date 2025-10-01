import allure

@allure.feature("API: Поиск")
@allure.story("TC-API-SEARCH-03: Успешный поиск книги с цифрами в названии")
def test_search_by_title_digits(api_session):
    url = "https://www.labirint.ru/search/1984/?stype=0"

    with allure.step("Отправляем GET-запрос на поиск по названию '1984'"):
        response = api_session.get(url)

    with allure.step("Проверяем, что статус-код равен 200"):
        assert response.status_code == 200

    with allure.step("Проверяем, что в ответе содержится '1984'"):
        assert "1984" in response.text
