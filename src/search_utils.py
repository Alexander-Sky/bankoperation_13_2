import re
from typing import List, Dict, Any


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
