"""
Тесты для модуля search_utils.
"""

from src.search_utils import count_by_categories, search_by_description


def test_search_by_description_found():
    """Тест поиска существующей строки в описании"""
    transactions = [
        {"description": "Перевод организации"},
        {"description": "Перевод с карты на карту"},
        {"description": "Открытие вклада"},
    ]
    result = search_by_description(transactions, "Перевод")
    assert len(result) == 2
    assert result[0]["description"] == "Перевод организации"
    assert result[1]["description"] == "Перевод с карты на карту"


def test_search_by_description_not_found():
    """Тест поиска несуществующей строки"""
    transactions = [{"description": "Перевод организации"}, {"description": "Перевод с карты на карту"}]
    result = search_by_description(transactions, "вклад")
    assert len(result) == 0
    assert result == []


def test_search_by_description_empty_list():
    """Тест поиска в пустом списке"""
    result = search_by_description([], "Перевод")
    assert result == []


def test_search_by_description_case_insensitive():
    """Тест регистронезависимого поиска"""
    transactions = [
        {"description": "перевод организации"},
        {"description": "ПЕРЕВОД С КАРТЫ"},
        {"description": "Открытие вклада"},
    ]
    result = search_by_description(transactions, "Перевод")
    assert len(result) == 2


def test_search_by_description_no_description():
    """Тест транзакций без поля description"""
    transactions = [{"description": "Перевод организации"}, {"amount": 100}, {"description": "Перевод с карты"}]
    result = search_by_description(transactions, "Перевод")
    assert len(result) == 2


def test_count_by_categories_basic():
    """Тест подсчёта по категориям"""
    transactions = [
        {"description": "Перевод организации"},
        {"description": "Перевод с карты на карту"},
        {"description": "Открытие вклада"},
        {"description": "Перевод со счета на счет"},
        {"description": "Открытие вклада"},
    ]
    categories = ["Перевод", "Открытие вклада"]
    result = count_by_categories(transactions, categories)
    assert result["Перевод"] == 3
    assert result["Открытие вклада"] == 2


def test_count_by_categories_empty():
    """Тест подсчёта в пустом списке"""
    result = count_by_categories([], ["Перевод", "Открытие"])
    assert result["Перевод"] == 0
    assert result["Открытие"] == 0


def test_count_by_categories_no_matches():
    """Тест подсчёта без совпадений"""
    transactions = [{"description": "Перевод организации"}, {"description": "Открытие вклада"}]
    categories = ["Закрытие", "Пополнение"]
    result = count_by_categories(transactions, categories)
    assert result["Закрытие"] == 0
    assert result["Пополнение"] == 0


def test_count_by_categories_mixed_case():
    """Тест подсчёта с разным регистром"""
    transactions = [{"description": "ПЕРЕВОД организации"}, {"description": "открытие вклада"}]
    categories = ["Перевод", "Открытие"]
    result = count_by_categories(transactions, categories)
    assert result["Перевод"] == 1
    assert result["Открытие"] == 1
