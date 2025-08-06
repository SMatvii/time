"""
Конвертер часу - перетворює години в хвилини та секунди

Цей модуль містить основну функціональність для конвертації годин
у хвилини та секунди з простим інтерфейсом користувача.
"""


def convert_hours_to_time(hours):
    """
    Конвертує години в хвилини та секунди
    
    Args:
        hours (float): Кількість годин для конвертації
        
    Returns:
        tuple: (хвилини, секунди)
    """
    minutes = hours * 60
    seconds = hours * 3600
    return minutes, seconds


def main():
    """Основна функція програми"""
    try:
        hours = float(input("Введіть кількість годин: "))
        
        if hours < 0:
            print("Помилка: Кількість годин не може бути від'ємною!")
            return
            
        minutes, seconds = convert_hours_to_time(hours)
        print(f"{hours} годин — це {minutes} хвилин або {seconds} секунд.")
        
    except ValueError:
        print("Помилка: Будь ласка, введіть коректне число!")
    except KeyboardInterrupt:
        print("\nПрограма перервана користувачем.")


if __name__ == "__main__":
    main()
