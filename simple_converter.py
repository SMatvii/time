# Оригінальний код користувача
# Ваш код з невеликими покращеннями

def original_time_converter():
    """Ваш оригінальний код з обробкою помилок"""
    try:
        hours = float(input("Введіть кількість годин: "))
        
        if hours < 0:
            print("Помилка: Кількість годин не може бути від'ємною!")
            return
            
        minutes = hours * 60
        seconds = hours * 3600
        
        print(f"{hours} годин — це {minutes} хвилин або {seconds} секунд.")
        
    except ValueError:
        print("Помилка: Будь ласка, введіть коректне число!")
    except KeyboardInterrupt:
        print("\nПрограма перервана користувачем.")


if __name__ == "__main__":
    print("=== Оригінальний конвертер часу ===")
    print("(Ваш код з мінімальними покращеннями)")
    print()
    
    original_time_converter()
