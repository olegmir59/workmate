"""
Тесты для модуля csv_reader.
"""

import pytest
import tempfile
import os
from src.csv_reader import CSVReader


class TestCSVReader:
    """Тесты для класса CSVReader."""
    
    def setup_method(self):
        """Настройка перед каждым тестом."""
        self.reader = CSVReader()
    
    def test_read_valid_csv(self):
        """Тест чтения валидного CSV файла."""
        csv_content = """name,brand,price,rating
iphone 15 pro,apple,999,4.9
galaxy s23 ultra,samsung,1199,4.8
redmi note 12,xiaomi,199,4.6"""
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            f.write(csv_content)
            temp_file = f.name
        
        try:
            products = self.reader.read_csv(temp_file)
            
            assert len(products) == 3
            assert products[0] == {
                'name': 'iphone 15 pro',
                'brand': 'apple',
                'price': 999.0,
                'rating': 4.9
            }
            assert products[1] == {
                'name': 'galaxy s23 ultra',
                'brand': 'samsung',
                'price': 1199.0,
                'rating': 4.8
            }
            assert products[2] == {
                'name': 'redmi note 12',
                'brand': 'xiaomi',
                'price': 199.0,
                'rating': 4.6
            }
        finally:
            os.unlink(temp_file)
    
    def test_read_empty_csv(self):
        """Тест чтения пустого CSV файла."""
        csv_content = """name,brand,price,rating"""
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            f.write(csv_content)
            temp_file = f.name
        
        try:
            products = self.reader.read_csv(temp_file)
            assert len(products) == 0
        finally:
            os.unlink(temp_file)
    
    def test_read_nonexistent_file(self):
        """Тест чтения несуществующего файла."""
        with pytest.raises(FileNotFoundError):
            self.reader.read_csv('nonexistent_file.csv')
    
    def test_read_invalid_csv_format(self):
        """Тест чтения CSV с неверным форматом."""
        csv_content = """name,brand,price
iphone 15 pro,apple,999"""
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            f.write(csv_content)
            temp_file = f.name
        
        try:
            with pytest.raises(ValueError):
                self.reader.read_csv(temp_file)
        finally:
            os.unlink(temp_file)
    
    def test_read_csv_with_invalid_data(self):
        """Тест чтения CSV с невалидными данными."""
        csv_content = """name,brand,price,rating
iphone 15 pro,apple,invalid_price,4.9"""
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            f.write(csv_content)
            temp_file = f.name
        
        try:
            with pytest.raises(ValueError):
                self.reader.read_csv(temp_file)
        finally:
            os.unlink(temp_file)
    
    def test_read_csv_with_whitespace(self):
        """Тест чтения CSV с пробелами в данных."""
        csv_content = """name,brand,price,rating
  iphone 15 pro  ,  apple  ,999,4.9"""
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            f.write(csv_content)
            temp_file = f.name
        
        try:
            products = self.reader.read_csv(temp_file)
            assert len(products) == 1
            assert products[0]['name'] == 'iphone 15 pro'
            assert products[0]['brand'] == 'apple'
        finally:
            os.unlink(temp_file)
