"""
Тести для конвертера часу

Цей модуль містить unit-тести для перевірки коректності
роботи функцій конвертації часу.
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'utils'))

from time_converter import convert_hours_to_time
from advanced_converter import TimeConverter
from time_utils import TimeUtils


def test_basic_conversion():
    """Тестує базову конвертацію годин"""
    print("Тестування базової конвертації...")
    
    # Тест 1: 1 година
    minutes, seconds = convert_hours_to_time(1)
    assert minutes == 60, f"Очікувалося 60 хвилин, отримано {minutes}"
    assert seconds == 3600, f"Очікувалося 3600 секунд, отримано {seconds}"
    
    # Тест 2: 2.5 години
    minutes, seconds = convert_hours_to_time(2.5)
    assert minutes == 150, f"Очікувалося 150 хвилин, отримано {minutes}"
    assert seconds == 9000, f"Очікувалося 9000 секунд, отримано {seconds}"
    
    # Тест 3: 0 годин
    minutes, seconds = convert_hours_to_time(0)
    assert minutes == 0, f"Очікувалося 0 хвилин, отримано {minutes}"
    assert seconds == 0, f"Очікувалося 0 секунд, отримано {seconds}"
    
    print("✓ Базова конвертація працює коректно")


def test_advanced_conversion():
    """Тестує розширену конвертацію"""
    print("Тестування розширеної конвертації...")
    
    converter = TimeConverter()
    
    # Тест 1: 24 години (1 день)
    result = converter.hours_to_all_units(24)
    assert result['години'] == 24
    assert result['хвилини'] == 1440
    assert result['секунди'] == 86400
    assert result['дні'] == 1
    
    print("✓ Розширена конвертація працює коректно")


def test_time_utils():
    """Тестує утилітні функції"""
    print("Тестування утилітних функцій...")
    
    utils = TimeUtils()
    
    # Тест парсингу рядків
    assert utils.parse_time_string("2 години") == 2.0
    assert utils.parse_time_string("120 хвилин") == 2.0
    assert utils.parse_time_string("7200 секунд") == 2.0
    
    # Тест форматування тривалості
    formatted = utils.format_duration(3661)  # 1 год 1 хв 1 сек
    assert "1 год" in formatted
    assert "1 хв" in formatted
    assert "1 сек" in formatted
    
    print("✓ Утилітні функції працюють коректно")


def run_all_tests():
    """Запускає всі тести"""
    print("=== Запуск тестів конвертера часу ===\n")
    
    try:
        test_basic_conversion()
        test_advanced_conversion()
        test_time_utils()
        
        print("\n✅ Всі тести пройшли успішно!")
        
    except AssertionError as e:
        print(f"\n❌ Тест не пройшов: {e}")
        return False
    except Exception as e:
        print(f"\n💥 Помилка під час тестування: {e}")
        return False
    
    return True


if __name__ == "__main__":
    run_all_tests()
