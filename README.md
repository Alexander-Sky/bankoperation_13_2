# Банковский виджет операций
## Описание проекта

Проект представляет собой набор инструментов для обработки банковских операций. 
Основные функции включают фильтрацию и сортировку операций по различным 
критериям, а также интерактивный интерфейс для работы с транзакциями.

## Установка

Требования

    Python 3.14+

    Poetry для управления зависимостями

### Установка проекта
bash

    # Клонирование репозитория

git clone https://github.com/Alexander-Sky/bankoperation_13_2.git
cd bankoperation_13_2

    # Установка зависимостей через Poetry

poetry install
poetry shell

    # Установка инструментов разработки
poetry add --group lint flake8 black isort mypy pytest
poetry add --group dev pytest-cov

# Структура проекта
Основные модули

    masks.py             - функции маскирования номеров карт и счетов

    widget.py            - функции форматирования данных для отображения

    processing.py        - функции обработки операций

    generators.py        - функции генерации тестовых данных

    conftest.py          - фикстуры для тестирования

    external_api.py      - работа с внешними API (курсы валют)

    operations_parser.py - парсер операций из JSON

    utils.py             - вспомогательные функции
    
    file_readers.py      - чтение финансовых операций из CSV и Excel файлов

    search_utils.py      - Новое! Поиск по описанию и подсчёт категорий

    main.py	             - Новое! Интерактивный интерфейс программы

# Новые возможности в версии 13.2

## Поиск по описанию

Функция search_by_description позволяет находить транзакции по ключевым словам в описании с использованием регулярных выражений.

python

from src.search_utils import search_by_description

    # Найти все переводы
result = search_by_description(transactions, "Перевод")


# Подсчёт категорий

Функция count_by_categories подсчитывает количество транзакций в каждой категории.

python

from src.search_utils import count_by_categories

categories = ["Перевод", "Открытие вклада", "Покупка"]
stats = count_by_categories(transactions, categories)
print(stats)  # {'Перевод': 55, 'Открытие вклада': 12, 'Покупка': 0}

# Интерактивный интерфейс

Запустите программу и следуйте инструкциям:

bash

poetry run python main.py
Программа предложит:

Выбрать тип файла (JSON, CSV, XLSX)

Выбрать статус операций (EXECUTED, CANCELED, PENDING)

Отсортировать по дате

Отфильтровать по рублям

Найти операции по ключевому слову


## Инструменты разработки

    isort - сортировка импортов

    black - форматирование кода

    flake8 - проверка стиля кода

    mypy - статическая типизация

    pytest - тестирование

    coverage - измерение покрытия

# Запуск

Запуск программы

bash

poetry run python main.py

# Запуск тестов
bash

    # Запуск всех тестов
poetry run pytest

    # Запуск с измерением покрытия
poetry run pytest --cov=src --cov-report=html

    # Запуск конкретного теста
poetry run pytest tests/test_search_utils.py -v

# Проверка стиля кода
bash

    # Проверка стиля
flake8

    # Форматирование кода
black .

    # Сортировка импортов
isort .

    # Проверка типов
mypy src

# Использование
## Импорт функций
python

from src.processing import filter_by_state, sort_by_date
from src.generators import card_number_generator
from src.search_utils import search_by_description, count_by_categories
from src.file_readers import read_csv_file, read_excel_file, read_json_file

## Примеры работы
Фильтрация операций
python

operations = [
    {'id': 41428829, 'state': 'EXECUTED', 'date': '2019-07-03T18:35:29.512364'},
    {'id': 939719570, 'state': 'EXECUTED', 'date': '2018-06-30T02:08:58.425572'},
    {'id': 594226727, 'state': 'CANCELED', 'date': '2018-09-12T21:27:25.241689'},
    {'id': 615064591, 'state': 'CANCELED', 'date': '2018-10-14T08:21:33.419441'}
]

## Фильтрация по умолчанию (EXECUTED)
filtered_operations = filter_by_state(operations)

## Фильтрация по CANCELED
cancelled_operations = filter_by_state(operations, 'CANCELED')

## Поиск по описанию
python
    # Найти все переводы 
transfers = search_by_description(operations, "Перевод")
print(f"Найдено переводов: {len(transfers)}")

## Декоратор логирования

Декоратор log предназначен для логирования выполнения функций.

## Параметры

    filename (опционально) - имя файла для записи логов

## Примеры использования
python

from src.decorators import log

@log()
def my_function(x, y):
    return x + y

@log(filename="mylog.txt")
def another_function():
    # код функции
    pass

# Тестирование

    Показатель	                Значение
    Всего тестов	            59
    Покрытие search_utils.py	100%
    Покрытие file_readers.py	66%
    Покрытие utils.py	        65%
    Общее покрытие       	    82%

## Генерация отчета о покрытии
bash

poetry run pytest --cov=src --cov-report=html
# Откройте htmlcov/index.html в браузере

## Вклад в проект

    Создайте новую ветку от develop

    Внесите изменения

    Создайте Pull Request в develop

    Дождитесь ревью
 
 