"""
Модуль для чтения CSV файлов с данными о продуктах.
"""

import csv
from typing import List, Dict, Any


class CSVReader:
    """Класс для чтения CSV файлов с данными о продуктах."""
    
    def read_csv(self, file_path: str) -> List[Dict[str, Any]]:
        """
        Читает CSV файл и возвращает список словарей с данными о продуктах.
        
        Args:
            file_path: Путь к CSV файлу
            
        Returns:
            Список словарей с данными о продуктах
            
        Raises:
            FileNotFoundError: Если файл не найден
            ValueError: Если файл имеет неверный формат
        """
        products = []
        
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                
                for row in reader:
                    # Валидируем и конвертируем данные
                    product = {
                        'name': row['name'].strip(),
                        'brand': row['brand'].strip(),
                        'price': float(row['price']),
                        'rating': float(row['rating'])
                    }
                    products.append(product)
                    
        except FileNotFoundError:
            raise FileNotFoundError(f"Файл {file_path} не найден")
        except (ValueError, KeyError) as e:
            raise ValueError(f"Ошибка в формате файла {file_path}: {e}")
        except Exception as e:
            raise ValueError(f"Ошибка при чтении файла {file_path}: {e}")
            
        return products
