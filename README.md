# Анализ рейтингов брендов

Скрипт для анализа рейтингов брендов из CSV файлов с данными о продуктах.

## Установка

```bash
pip install -r requirements.txt
```

## Использование

```bash
python main.py --files products1.csv products2.csv --report average-rating
```

### Параметры

- `--files` - пути к CSV файлам для анализа (можно указать несколько)
- `--report` - название отчета для генерации

### Доступные отчеты

- `average-rating` - средний рейтинг по брендам

## Формат данных

CSV файлы должны содержать следующие колонки:
- `name` - название продукта
- `brand` - бренд
- `price` - цена
- `rating` - рейтинг

## Примеры запуска

```bash
# Анализ одного файла
python main.py --files products1.csv --report average-rating

# Анализ нескольких файлов
python main.py --files products1.csv products2.csv --report average-rating
```

## Добавление новых отчетов

Для добавления нового типа отчета:

1. Добавьте новый метод в класс `ReportGenerator` с префиксом `_generate_`
2. Зарегистрируйте его в словаре `_report_types` в конструкторе
3. Напишите тесты для нового отчета

Пример:
```python
def _generate_average_price_report(self, products):
    # Логика генерации отчета
    pass

def __init__(self):
    self._report_types = {
        'average-rating': self._generate_average_rating_report,
        'average-price': self._generate_average_price_report  # Новый отчет
    }
```

## Тестирование

```bash
# Запуск всех тестов
pytest

# Запуск с покрытием
pytest --cov=src

# Запуск конкретного теста
pytest tests/test_csv_reader.py
```
