"""
Приклади використання конвертера часу

Цей файл демонструє різні способи використання
функцій конвертації часу в ваших власних програмах.
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'utils'))

from time_converter import convert_hours_to_time
from advanced_converter import TimeConverter
from time_utils import TimeUtils


def example_basic_usage():
    """Приклад базового використання"""
    print("=== Приклад 1: Базове використання ===")
    
    hours_list = [1, 2.5, 0.5, 8, 24]
    
    for hours in hours_list:
        minutes, seconds = convert_hours_to_time(hours)
        print(f"{hours} год → {minutes} хв → {seconds} сек")
    
    print()


def example_advanced_usage():
    """Приклад розширеного використання"""
    print("=== Приклад 2: Розширене використання ===")
    
    converter = TimeConverter()
    
    work_day = 8
    result = converter.hours_to_all_units(work_day)
    formatted = converter.format_time_output(result)
    
    print(f"Робочий день: {formatted}")
    
    week_hours = 7 * 24
    week_result = converter.hours_to_all_units(week_hours)
    week_formatted = converter.format_time_output(week_result)
    
    print(f"Тиждень: {week_formatted}")
    print()


def example_utilities_usage():
    """Приклад використання утилітних функцій"""
    print("=== Приклад 3: Утилітні функції ===")
    
    utils = TimeUtils()
    
    time_strings = [
        "2 години",
        "90 хвилин", 
        "5400 секунд",
        "1.5 год"
    ]
    
    print("Парсинг рядків:")
    for time_str in time_strings:
        parsed = utils.parse_time_string(time_str)
        print(f"'{time_str}' → {parsed} годин")
    
    print("\nФорматування тривалості:")
    durations = [3661, 75, 7200, 90]
    for duration in durations:
        formatted = utils.format_duration(duration)
        print(f"{duration} сек → {formatted}")
    
    print("\nРізниця в часі:")
    time1, time2 = 2.0, 5.5
    diff = utils.time_difference(time1, time2)
    print(f"Різниця між {time1} і {time2} годинами:")
    for unit, value in diff.items():
        print(f"  {unit}: {value}")
    
    print()


def example_practical_application():
    """Практичний приклад застосування"""
    print("=== Приклад 4: Практичне застосування ===")
    
    # Розрахунок часу для різних активностей
    activities = {
        "Сон": 8,
        "Робота": 8,
        "Їжа": 1.5,
        "Транспорт": 1,
        "Відпочинок": 3,
        "Інше": 2.5
    }
    
    converter = TimeConverter()
    
    print("Розподіл часу на день:")
    total_minutes = 0
    
    for activity, hours in activities.items():
        time_data = converter.hours_to_all_units(hours)
        minutes = time_data['хвилини']
        total_minutes += minutes
        
        print(f"{activity:12}: {hours:4} год ({minutes:5.0f} хв)")
    
    print(f"{'Всього':12}: {total_minutes/60:4.1f} год ({total_minutes:5.0f} хв)")
    
    # Перевірка, чи вміщується все в 24 години
    if total_minutes <= 1440:
        free_time = 1440 - total_minutes
        print(f"{'Вільний час':12}: {free_time/60:4.1f} год ({free_time:5.0f} хв)")
    else:
        overtime = total_minutes - 1440
        print(f"⚠️  Перевищення: {overtime/60:.1f} год ({overtime:.0f} хв)")
    
    print()


def example_time_calculator():
    """Приклад калькулятора часу"""
    print("=== Приклад 5: Калькулятор часу ===")
    
    # Розрахунок часу на проект
    tasks = [
        ("Планування", 2),
        ("Розробка", 15.5),
        ("Тестування", 4),
        ("Документація", 3),
        ("Деплой", 1.5)
    ]
    
    converter = TimeConverter()
    utils = TimeUtils()
    
    print("Оцінка часу на проект:")
    total_hours = 0
    
    for task, hours in tasks:
        total_hours += hours
        time_data = converter.hours_to_all_units(hours)
        
        print(f"{task:15}: {hours:5.1f} год ({time_data['хвилини']:6.0f} хв)")
    
    print("-" * 40)
    
    total_time_data = converter.hours_to_all_units(total_hours)
    print(f"{'Загальний час':15}: {total_hours:5.1f} год ({total_time_data['хвилини']:6.0f} хв)")
    print(f"{'У робочих днях':15}: {total_hours/8:5.1f} днів")
    
    # Форматування загального часу
    total_seconds = total_time_data['секунди']
    formatted_duration = utils.format_duration(total_seconds)
    print(f"{'Формат читання':15}: {formatted_duration}")


def main():
    """Головна функція з прикладами"""
    print("🕒 Демонстрація можливостей конвертера часу\n")
    
    try:
        example_basic_usage()
        example_advanced_usage()
        example_utilities_usage()
        example_practical_application()
        example_time_calculator()
        
        print("✅ Всі приклади виконано успішно!")
        
    except Exception as e:
        print(f"❌ Помилка під час виконання прикладів: {e}")


if __name__ == "__main__":
    main()
