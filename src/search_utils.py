import re
from typing import List, Dict, Any
from collections import Counter


def search_by_description(transactions: List[Dict[str, Any]], search_str: str) -> List[Dict[str, Any]]:
    """
    Ищет транзакции по строке в описании с использованием регулярных выражений.

    Args:
        transactions: Список транзакций
        search_str: Строка для поиска

    Returns:
        List[Dict[str, Any]]: Транзакции, в описании которых найдена строка
    """
    pattern = re.compile(re.escape(search_str), re.IGNORECASE)
    return [
        t for t in transactions
        if pattern.search(t.get('description', ''))
    ]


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
        description = transaction.get('description', '').lower()
        for category in categories:
            if category.lower() in description:
                result[category] += 1

    return result
