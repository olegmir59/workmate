#!/usr/bin/env python3
"""
Скрипт для анализа рейтингов брендов из CSV файлов.
"""

import argparse
import sys
from pathlib import Path

from src.csv_reader import CSVReader
from src.report_generator import ReportGenerator


def main():
    """Основная функция скрипта."""
    parser = argparse.ArgumentParser(
        description="Анализ рейтингов брендов из CSV файлов"
    )
    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="Пути к CSV файлам для анализа"
    )
    parser.add_argument(
        "--report",
        required=True,
        help="Название отчета для генерации"
    )
    
    args = parser.parse_args()
    
    # Проверяем существование файлов
    for file_path in args.files:
        if not Path(file_path).exists():
            print(f"Ошибка: Файл {file_path} не найден")
            sys.exit(1)
    
    try:
        # Читаем данные из всех файлов
        reader = CSVReader()
        all_products = []
        
        for file_path in args.files:
            products = reader.read_csv(file_path)
            all_products.extend(products)
        
        # Генерируем отчет
        generator = ReportGenerator()
        report = generator.generate_report(args.report, all_products)
        
        if report is None:
            print(f"Ошибка: Неизвестный тип отчета '{args.report}'")
            print("Доступные отчеты: average-rating")
            sys.exit(1)
        
        # Выводим отчет
        print(report)
        
    except Exception as e:
        print(f"Ошибка при обработке данных: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
