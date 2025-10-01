import allure

@allure.feature("API: Поиск")
@allure.story("TC-API-SEARCH-08: Поиск с очень длинным запросом (1000+ символов)")
def test_search_long_query(api_session):
    long_query = (
        "Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Aenean commodo ligula eget dolor. "
        "Aenean massa. Cum sociis natoque penatibus et magnis dis parturient montes, nascetur ridiculus mus. "
        "Donec quam felis, ultricies nec, pellentesque eu, pretium quis, sem. Nulla consequat massa quis enim. "
        "Donec pede justo, fringilla vel, aliquet nec, vulputate eget, arcu. In enim justo, rhoncus ut, imperdiet a, "
        "venenatis vitae, justo. Nullam dictum felis eu pede mollis pretium. Integer tincidunt. Cras dapibus. "
        "Vivamus elementum semper nisi. Aenean vulputate eleifend tellus. Aenean leo ligula, porttitor eu, "
        "consequat vitae, eleifend ac, enim. Aliquam lorem ante, dapibus in, viverra quis, feugiat a, tellus. "
        "Phasellus viverra nulla ut metus varius laoreet. Quisque rutrum. Aenean imperdiet. Etiam ultricies nisi vel augue. "
        "Curabitur ullamcorper ultricies nisi. Nam eget dui. Etiam rhoncus. Maecenas tempus,"
    )
    url = f"https://www.labirint.ru/search/{long_query}/?stype=0"

    with allure.step("Отправляем GET-запрос с очень длинным поисковым запросом"):
        response = api_session.get(url)

    with allure.step("Проверяем, что сервер не упал и вернул HTML"):
        assert response.status_code == 200
        assert "<html" in response.text
        assert "DOCTYPE html" in response.text
        assert "500 Internal Server Error" not in response.text
