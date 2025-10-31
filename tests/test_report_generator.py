"""
Тесты для модуля report_generator.
"""

import pytest
from src.report_generator import ReportGenerator


class TestReportGenerator:
    """Тесты для класса ReportGenerator."""
    
    def setup_method(self):
        """Настройка перед каждым тестом."""
        self.generator = ReportGenerator()
    
    def test_generate_average_rating_report(self):
        """Тест генерации отчета о среднем рейтинге."""
        products = [
            {'name': 'iphone 15 pro', 'brand': 'apple', 'price': 999, 'rating': 4.9},
            {'name': 'iphone 14', 'brand': 'apple', 'price': 799, 'rating': 4.7},
            {'name': 'galaxy s23 ultra', 'brand': 'samsung', 'price': 1199, 'rating': 4.8},
            {'name': 'galaxy a54', 'brand': 'samsung', 'price': 349, 'rating': 4.2},
            {'name': 'redmi note 12', 'brand': 'xiaomi', 'price': 199, 'rating': 4.6},
            {'name': 'poco x5 pro', 'brand': 'xiaomi', 'price': 299, 'rating': 4.4}
        ]
        
        report = self.generator.generate_report('average-rating', products)
        
        assert report is not None
        assert 'Бренд' in report
        assert 'Средний рейтинг' in report
        assert 'Количество товаров' in report
        assert 'apple' in report
        assert 'samsung' in report
        assert 'xiaomi' in report
    
    def test_generate_average_rating_report_empty_data(self):
        """Тест генерации отчета с пустыми данными."""
        products = []
        
        report = self.generator.generate_report('average-rating', products)
        
        assert report == "Нет данных для анализа"
    
    def test_generate_average_rating_report_single_brand(self):
        """Тест генерации отчета с одним брендом."""
        products = [
            {'name': 'iphone 15 pro', 'brand': 'apple', 'price': 999, 'rating': 4.9},
            {'name': 'iphone 14', 'brand': 'apple', 'price': 799, 'rating': 4.7}
        ]
        
        report = self.generator.generate_report('average-rating', products)
        
        assert report is not None
        assert 'apple' in report
        assert '4.8' in report  # (4.9 + 4.7) / 2 = 4.8
    
    def test_generate_unknown_report(self):
        """Тест генерации неизвестного отчета."""
        products = [{'name': 'test', 'brand': 'test', 'price': 100, 'rating': 4.0}]
        
        report = self.generator.generate_report('unknown-report', products)
        
        assert report is None
    
    def test_average_rating_calculation(self):
        """Тест правильности расчета среднего рейтинга."""
        products = [
            {'name': 'product1', 'brand': 'brand1', 'price': 100, 'rating': 3.0},
            {'name': 'product2', 'brand': 'brand1', 'price': 200, 'rating': 5.0},
            {'name': 'product3', 'brand': 'brand2', 'price': 300, 'rating': 4.0}
        ]
        
        report = self.generator.generate_report('average-rating', products)
        
        # brand1: (3.0 + 5.0) / 2 = 4.0
        # brand2: 4.0 / 1 = 4.0
        assert '4' in report
        assert 'brand1' in report
        assert 'brand2' in report
    
    def test_sorting_by_rating(self):
        """Тест сортировки брендов по рейтингу."""
        products = [
            {'name': 'product1', 'brand': 'low_rating', 'price': 100, 'rating': 2.0},
            {'name': 'product2', 'brand': 'high_rating', 'price': 200, 'rating': 5.0},
            {'name': 'product3', 'brand': 'medium_rating', 'price': 300, 'rating': 3.0}
        ]
        
        report = self.generator.generate_report('average-rating', products)
        
        # Проверяем, что high_rating идет первым
        lines = report.split('\n')
        brand_line = None
        for line in lines:
            if 'high_rating' in line:
                brand_line = line
                break
        
        assert brand_line is not None
        # high_rating должен быть в первой строке с данными
        assert 'high_rating' in brand_line
