"""
Модуль для генерации отчетов по данным о продуктах.
"""

from typing import List, Dict, Any, Optional
from tabulate import tabulate


class ReportGenerator:
    """Класс для генерации различных типов отчетов."""
    
    def __init__(self):
        """Инициализация генератора отчетов."""
        self._report_types = {
            'average-rating': self._generate_average_rating_report
        }
    
    def generate_report(self, report_type: str, products: List[Dict[str, Any]]) -> Optional[str]:
        """
        Генерирует отчет указанного типа.
        
        Args:
            report_type: Тип отчета для генерации
            products: Список данных о продуктах
            
        Returns:
            Строка с отчетом или None, если тип отчета неизвестен
        """
        if report_type not in self._report_types:
            return None
            
        return self._report_types[report_type](products)
    
    def _generate_average_rating_report(self, products: List[Dict[str, Any]]) -> str:
        """
        Генерирует отчет о среднем рейтинге по брендам.
        
        Args:
            products: Список данных о продуктах
            
        Returns:
            Строка с отчетом в виде таблицы
        """
        if not products:
            return "Нет данных для анализа"
        
        # Группируем продукты по брендам
        brand_ratings = {}
        for product in products:
            brand = product['brand']
            rating = product['rating']
            
            if brand not in brand_ratings:
                brand_ratings[brand] = []
            brand_ratings[brand].append(rating)
        
        # Вычисляем средний рейтинг для каждого бренда
        brand_averages = []
        for brand, ratings in brand_ratings.items():
            average_rating = sum(ratings) / len(ratings)
            brand_averages.append({
                'brand': brand,
                'average_rating': round(average_rating, 2),
                'products_count': len(ratings)
            })
        
        # Сортируем по убыванию рейтинга
        brand_averages.sort(key=lambda x: x['average_rating'], reverse=True)
        
        # Формируем таблицу
        headers = ['Бренд', 'Средний рейтинг', 'Количество товаров']
        table_data = [
            [item['brand'], item['average_rating'], item['products_count']]
            for item in brand_averages
        ]
        
        return tabulate(table_data, headers=headers, tablefmt='grid')
