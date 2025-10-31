"""
Тесты для основного модуля main.
"""

import pytest
import tempfile
import os
import subprocess
import sys
from pathlib import Path


class TestMain:
    """Тесты для основного модуля."""
    
    def test_main_with_valid_files(self):
        """Тест запуска скрипта с валидными файлами."""
        # Создаем временные CSV файлы
        csv_content1 = """name,brand,price,rating
iphone 15 pro,apple,999,4.9
galaxy s23 ultra,samsung,1199,4.8"""
        
        csv_content2 = """name,brand,price,rating
redmi note 12,xiaomi,199,4.6
iphone 14,apple,799,4.7"""
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f1:
            f1.write(csv_content1)
            temp_file1 = f1.name
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f2:
            f2.write(csv_content2)
            temp_file2 = f2.name
        
        try:
            # Запускаем скрипт
            result = subprocess.run([
                sys.executable, 'main.py',
                '--files', temp_file1, temp_file2,
                '--report', 'average-rating'
            ], capture_output=True, text=True)
            
            assert result.returncode == 0
            assert 'Бренд' in result.stdout
            assert 'apple' in result.stdout
            assert 'samsung' in result.stdout
            assert 'xiaomi' in result.stdout
            
        finally:
            os.unlink(temp_file1)
            os.unlink(temp_file2)
    
    def test_main_with_nonexistent_file(self):
        """Тест запуска скрипта с несуществующим файлом."""
        result = subprocess.run([
            sys.executable, 'main.py',
            '--files', 'nonexistent_file.csv',
            '--report', 'average-rating'
        ], capture_output=True, text=True)
        
        assert result.returncode == 1
        assert 'не найден' in result.stdout
    
    def test_main_with_invalid_report(self):
        """Тест запуска скрипта с невалидным отчетом."""
        csv_content = """name,brand,price,rating
iphone 15 pro,apple,999,4.9"""
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            f.write(csv_content)
            temp_file = f.name
        
        try:
            result = subprocess.run([
                sys.executable, 'main.py',
                '--files', temp_file,
                '--report', 'invalid-report'
            ], capture_output=True, text=True)
            
            assert result.returncode == 1
            assert 'Неизвестный тип отчета' in result.stdout
            
        finally:
            os.unlink(temp_file)
    
    def test_main_without_required_arguments(self):
        """Тест запуска скрипта без обязательных аргументов."""
        result = subprocess.run([
            sys.executable, 'main.py'
        ], capture_output=True, text=True)
        
        assert result.returncode == 2
        assert 'required' in result.stderr.lower()
    
    def test_main_with_help(self):
        """Тест вывода справки."""
        result = subprocess.run([
            sys.executable, 'main.py', '--help'
        ], capture_output=True, text=True)
        
        assert result.returncode == 0
        assert '--files' in result.stdout
        assert '--report' in result.stdout
