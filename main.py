"""
Головний файл проекту Конвертер Часу

Цей файл надає простий інтерфейс для запуску різних
компонентів проекту конвертера часу.
"""

import os
import sys


def show_menu():
    """Показує головне меню"""
    print("🕒 === КОНВЕРТЕР ЧАСУ ===")
    print()
    print("Оберіть дію:")
    print("1. Запустити базовий конвертер")
    print("2. Запустити розширений конвертер") 
    print("3. Запустити тести")
    print("4. Показати приклади використання")
    print("5. Показати довідку")
    print("0. Вихід")
    print()


def run_basic_converter():
    """Запускає базовий конвертер"""
    print("\n=== Запуск базового конвертера ===")
    try:
        # Додаємо шлях до src
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
        from time_converter import main
        main()
    except ImportError as e:
        print(f"Помилка імпорту: {e}")
        print("Переконайтеся, що файл src/time_converter.py існує")
    except Exception as e:
        print(f"Помилка виконання: {e}")


def run_advanced_converter():
    """Запускає розширений конвертер"""
    print("\n=== Запуск розширеного конвертера ===")
    try:
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
        from advanced_converter import interactive_converter
        interactive_converter()
    except ImportError as e:
        print(f"Помилка імпорту: {e}")
        print("Переконайтеся, що файл src/advanced_converter.py існує")
    except Exception as e:
        print(f"Помилка виконання: {e}")


def run_tests():
    """Запускає тести"""
    print("\n=== Запуск тестів ===")
    try:
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'tests'))
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'utils'))
        from test_converter import run_all_tests
        run_all_tests()
    except ImportError as e:
        print(f"Помилка імпорту: {e}")
        print("Переконайтеся, що всі тестові файли існують")
    except Exception as e:
        print(f"Помилка виконання: {e}")


def show_examples():
    """Показує приклади використання"""
    print("\n=== Приклади використання ===")
    try:
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'examples'))
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'utils'))
        from usage_examples import main
        main()
    except ImportError as e:
        print(f"Помилка імпорту: {e}")
        print("Переконайтеся, що файли прикладів існують")
    except Exception as e:
        print(f"Помилка виконання: {e}")


def show_help():
    """Показує довідку"""
    print("\n=== ДОВІДКА ===")
    print()
    print("📁 Структура проекту:")
    print("  src/           - Основний код програм")
    print("  utils/         - Допоміжні функції")
    print("  tests/         - Тести програм")
    print("  examples/      - Приклади використання")
    print("  docs/          - Документація")
    print()
    print("🚀 Швидкий старт:")
    print("  1. Для простої конвертації - оберіть пункт 1")
    print("  2. Для розширених можливостей - пункт 2")
    print("  3. Для перевірки роботи - пункт 3 (тести)")
    print()
    print("📖 Детальна документація:")
    print("  Див. файли в папці docs/")
    print("  - README.md - загальний опис")
    print("  - user_guide.md - посібник користувача")
    print()
    print("🔧 Технічні деталі:")
    print("  - Python 3.6+")
    print("  - Тільки стандартна бібліотека")
    print("  - Підтримка Unicode (українська мова)")
    print()


def main():
    """Головна функція програми"""
    while True:
        try:
            show_menu()
            choice = input("Ваш вибір (0-5): ").strip()
            
            if choice == "0":
                print("\nДякуємо за використання конвертера часу! 👋")
                break
            elif choice == "1":
                run_basic_converter()
            elif choice == "2":
                run_advanced_converter()
            elif choice == "3":
                run_tests()
            elif choice == "4":
                show_examples()
            elif choice == "5":
                show_help()
            else:
                print("\n❌ Невірний вибір. Оберіть число від 0 до 5.")
            
            if choice != "0":
                input("\nНатисніть Enter для повернення до меню...")
                print()
                
        except KeyboardInterrupt:
            print("\n\nПрограму перервано користувачем. До побачення! 👋")
            break
        except Exception as e:
            print(f"\n❌ Неочікувана помилка: {e}")
            input("Натисніть Enter для продовження...")


if __name__ == "__main__":
    main()
