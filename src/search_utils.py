import re
from collections import Counter
from typing import Any, Dict, List


def search_by_description(transactions: List[Dict[str, Any]], search_str: str) -> List[Dict[str, Any]]:
    """
    Ищет транзакции по строке в описании с использованием регулярных выражений.
    """
    print(f"Поиск '{search_str}' в {len(transactions)} транзакциях")
    pattern = re.compile(re.escape(search_str), re.IGNORECASE)

    result = []
    for t in transactions:
        description = t.get("description", "")
        if pattern.search(description):
            print(f"НАЙДЕНО: {description}")
            result.append(t)

    # print(f"Найдено: {len(result)}") #-для проверки вывода
    return result


def count_by_categories(transactions: List[Dict[str, Any]], categories: List[str]) -> Dict[str, int]:
    """
    Подсчитывает количество транзакций в каждой категории на основе описания.

    Args:
        transactions: Список транзакций
        categories: Список категорий для поиска

    Returns:
        Dict[str, int]: Словарь {категория: количество}
    """
    result = {category: 0 for category in categories}

    for transaction in transactions:
        description = transaction.get("description", "").lower()
        for category in categories:
            if category.lower() in description:
                result[category] += 1

    return result
