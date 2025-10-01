import allure

@allure.feature("API: Поиск")
@allure.story("TC-API-SEARCH-05: Пустой поисковый запрос")
def test_search_empty_query(api_session):
    url = "https://www.labirint.ru/search/"

    with allure.step("Отправляем GET-запрос без параметров"):
        response = api_session.get(url)

    with allure.step("Проверяем, что статус-код равен 200"):
        assert response.status_code == 200

    with allure.step("Проверяем, что сервер не вернул ошибку и отдал HTML"):
        assert "<html" in response.text
        assert "DOCTYPE html" in response.text
        assert "buy-link" in response.text  # подтверждаем, что товары отображаются
