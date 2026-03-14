"""
Главный модуль программы для работы с банковскими транзакциями.
Предоставляет интерактивный интерфейс для выбора файла, фильтрации и сортировки.
"""

from src.processing import filter_by_state, sort_by_date
from src.search_utils import search_by_description
from src.utils import filter_by_currency

import logging
from typing import List, Dict, Any

from src.file_readers import read_csv_file, read_excel_file, read_json_file

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(filename)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)


def print_welcome() -> None:
    """Выводит приветственное сообщение и меню выбора файла."""
    print("Привет! Добро пожаловать в программу работы с банковскими транзакциями.")
    print("Выберите необходимый пункт меню:")
    print("1. Получить информацию о транзакциях из JSON-файла")
    print("2. Получить информацию о транзакциях из CSV-файла")
    print("3. Получить информацию о транзакциях из XLSX-файла")


def get_file_choice() -> int:
    """Запрашивает у пользователя выбор файла и возвращает номер пункта."""
    while True:
        try:
            choice = int(input("Пользователь: "))
            if 1 <= choice <= 3:
                return choice
            else:
                print("Пожалуйста, введите число от 1 до 3.")
        except ValueError:
            print("Пожалуйста, введите число.")


def get_status_filter() -> str:
    """Запрашивает у пользователя статус для фильтрации и возвращает его в верхнем регистре."""
    valid_statuses = ["EXECUTED", "CANCELED", "PENDING"]
    print("\nВведите статус, по которому необходимо выполнить фильтрацию.")
    print(f"Доступные для фильтровки статусы: {', '.join(valid_statuses)}")

    while True:
        status = input("Пользователь: ").strip().upper()
        if status in valid_statuses:
            print(f"Операции отфильтрованы по статусу \"{status}\"")
            return status
        else:
            print(f"Статус операции \"{status}\" недоступен.")


def get_sort_choice() -> tuple[bool, bool]:
    """Запрашивает у пользователя параметры сортировки."""
    # Сортировка по дате
    while True:
        answer = input("\nОтсортировать операции по дате? Да/Нет: ").strip().lower()
        if answer in ["да", "нет", "lf", "ytn"]:
            sort_by_date_flag = answer in ["да", "lf"]
            break
        print("Пожалуйста, ответьте 'Да' или 'Нет'.")

    # Направление сортировки
    sort_reverse = False
    if sort_by_date_flag:
        while True:
            direction = input("Отсортировать по возрастанию или по убыванию? ").strip().lower()
            if direction in ["по возрастанию", "возрастанию", "возрастание", "по убыванию", "убыванию", "убывание"]:
                sort_reverse = "убыв" in direction
                break
            print("Пожалуйста, ответьте 'по возрастанию' или 'по убыванию'.")

    return sort_by_date_flag, sort_reverse


def get_ruble_only() -> bool:
    """Запрашивает, нужно ли фильтровать только рублёвые транзакции."""
    while True:
        answer = input("\nВыводить только рублевые транзакции? Да/Нет: ").strip().lower()
        if answer in ["да", "нет", "lf", "ytn"]:
            return answer in ["да", "lf"]
        print("Пожалуйста, ответьте 'Да' или 'Нет'.")


def get_search_string() -> str | None:
    """Запрашивает строку для поиска в описании или None, если поиск не нужен."""
    while True:
        answer = input("\nОтфильтровать список транзакций по определенному слову в описании? Да/Нет: ").strip().lower()
        if answer in ["да", "нет", "lf", "ytn"]:
            if answer in ["да", "lf"]:
                return input("Введите строку для поиска: ").strip()
            return None
        print("Пожалуйста, ответьте 'Да' или 'Нет'.")


def print_transactions(transactions: List[Dict[str, Any]]) -> None:
    """Выводит отформатированный список транзакций."""
    if not transactions:
        print("\nНе найдено ни одной транзакции, подходящей под ваши условия фильтрации")
        return

    print(f"\nВсего банковских операций в выборке: {len(transactions)}")
    # TODO: добавить форматированный вывод транзакций
    for transaction in transactions:
        print(transaction)  # временно


def main() -> None:
    """Основная функция программы."""
    logging.info("Программа запущена")

    print_welcome()
    file_choice = get_file_choice()
    file_type = ["JSON", "CSV", "XLSX"][file_choice - 1]
    print(f"Для обработки выбран {file_type}-файл.")
    logging.info(f"Выбран {file_type}-файл")

    # Загрузка транзакций
    transactions = []
    if file_choice == 1:
        transactions = read_json_file('data/operations.json')
    elif file_choice == 2:
        transactions = read_csv_file('data/transactions.csv')
    else:
        transactions = read_excel_file('data/transactions_excel.xlsx')

    if not transactions:
        print("Не удалось загрузить транзакции или файл пуст.")
        return
    logging.info(f"Загружено {len(transactions)} транзакций")

    status = get_status_filter()
    logging.info(f"Выбран статус: {status}")

    sort_by_date_flag, sort_reverse = get_sort_choice()
    logging.info(f"Сортировка по дате: {sort_by_date_flag}, по убыванию: {sort_reverse}")

    ruble_only = get_ruble_only()
    logging.info(f"Фильтр по рублям: {ruble_only}")

    search_str = get_search_string()
    if search_str:
        logging.info(f"Поиск по строке: {search_str}")

    # Применяем фильтры
    filtered = filter_by_state(transactions, status)
    logging.info(f"После фильтра по статусу: {len(filtered)} транзакций")

    if ruble_only:
        filtered = filter_by_currency(filtered, 'RUB')
        logging.info(f"После фильтра по рублям: {len(filtered)} транзакций")

    if search_str:
        filtered = search_by_description(filtered, search_str)
        logging.info(f"После поиска по строке '{search_str}': {len(filtered)} транзакций")

    if sort_by_date_flag:
        filtered = sort_by_date(filtered, not sort_reverse)  # sort_by_date ожидает reverse=True для убывания
        logging.info(f"После сортировки: {len(filtered)} транзакций")

    print_transactions(filtered)


if __name__ == "__main__":
    main()