"""
Розширений конвертер часу з додатковими функціями

Цей модуль містить розширені функції для роботи з часом:
- Конвертація в різні одиниці часу
- Форматування виводу
- Валідація даних
"""

from typing import Dict, Union


class TimeConverter:
    """Клас для конвертації часу між різними одиницями"""
    
    MINUTES_PER_HOUR = 60
    SECONDS_PER_HOUR = 3600
    SECONDS_PER_MINUTE = 60
    HOURS_PER_DAY = 24
    MINUTES_PER_DAY = 1440
    SECONDS_PER_DAY = 86400
    
    @staticmethod
    def hours_to_all_units(hours: float) -> Dict[str, float]:
        """
        Конвертує години в усі доступні одиниці часу
        
        Args:
            hours (float): Кількість годин
            
        Returns:
            Dict[str, float]: Словник з усіма одиницями часу
        """
        return {
            'години': hours,
            'хвилини': hours * TimeConverter.MINUTES_PER_HOUR,
            'секунди': hours * TimeConverter.SECONDS_PER_HOUR,
            'дні': hours / TimeConverter.HOURS_PER_DAY
        }
    
    @staticmethod
    def format_time_output(time_data: Dict[str, float]) -> str:
        """
        Форматує вивід результатів конвертації
        
        Args:
            time_data (Dict[str, float]): Дані про час
            
        Returns:
            str: Відформатований рядок
        """
        result = []
        for unit, value in time_data.items():
            if unit == 'дні' and value < 1:
                result.append(f"{value:.4f} {unit}")
            else:
                result.append(f"{value:g} {unit}")
        
        return " = ".join(result)
    
    @staticmethod
    def validate_hours(hours_input: str) -> float:
        """
        Валідує та конвертує введення користувача
        
        Args:
            hours_input (str): Введення користувача
            
        Returns:
            float: Валідна кількість годин
            
        Raises:
            ValueError: Якщо введення некоректне
        """
        try:
            hours = float(hours_input)
            if hours < 0:
                raise ValueError("Кількість годин не може бути від'ємною!")
            return hours
        except ValueError as e:
            if "could not convert" in str(e):
                raise ValueError("Будь ласка, введіть коректне число!")
            raise


def interactive_converter():
    """Інтерактивний режим конвертера"""
    converter = TimeConverter()
    
    print("=== Розширений конвертер часу ===")
    print("Натисніть Ctrl+C для виходу\n")
    
    while True:
        try:
            hours_input = input("Введіть кількість годин: ")
            hours = converter.validate_hours(hours_input)
            
            time_data = converter.hours_to_all_units(hours)
            formatted_output = converter.format_time_output(time_data)
            
            print(f"Результат: {formatted_output}\n")
            
        except ValueError as e:
            print(f"Помилка: {e}\n")
        except KeyboardInterrupt:
            print("\nДякуємо за використання конвертера часу!")
            break


if __name__ == "__main__":
    interactive_converter()
