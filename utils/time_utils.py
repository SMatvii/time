"""
Утилітні функції для роботи з часом

Цей модуль містить допоміжні функції та константи
для роботи з різними одиницями часу.
"""

import re
from typing import Optional, Dict


class TimeUtils:
    """Допоміжні функції для роботи з часом"""
    
    @staticmethod
    def parse_time_string(time_str: str) -> Optional[float]:
        """
        Парсить рядок з часом у різних форматах
        
        Підтримувані формати:
        - "2.5 години", "2,5 годин"
        - "150 хвилин", "150 хв"
        - "9000 секунд", "9000 сек"
        
        Args:
            time_str (str): Рядок з часом
            
        Returns:
            Optional[float]: Кількість годин або None якщо не вдалося розпарсити
        """
        time_str = time_str.lower().strip()
        
        # Замінюємо кому на крапку для українського формату
        time_str = time_str.replace(',', '.')
        
        # Шаблони для різних одиниць часу
        patterns = {
            r'(\d+(?:\.\d+)?)\s*(?:години?|годин|год|h)': 1,  # години
            r'(\d+(?:\.\d+)?)\s*(?:хвилин[иа]?|хв|min|m)': 1/60,  # хвилини
            r'(\d+(?:\.\d+)?)\s*(?:секунд[иа]?|сек|sec|s)': 1/3600,  # секунди
        }
        
        for pattern, multiplier in patterns.items():
            match = re.search(pattern, time_str)
            if match:
                value = float(match.group(1))
                return value * multiplier
        
        return None
    
    @staticmethod
    def format_duration(seconds: float) -> str:
        """
        Форматує тривалість у зручний для читання формат
        
        Args:
            seconds (float): Кількість секунд
            
        Returns:
            str: Відформатований рядок (наприклад, "2 год 30 хв 15 сек")
        """
        if seconds < 0:
            return "Невірне значення"
        
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        
        parts = []
        if hours > 0:
            parts.append(f"{hours} год")
        if minutes > 0:
            parts.append(f"{minutes} хв")
        if secs > 0 or not parts:
            parts.append(f"{secs} сек")
        
        return " ".join(parts)
    
    @staticmethod
    def time_difference(time1: float, time2: float) -> Dict[str, float]:
        """
        Обчислює різницю між двома значеннями часу в годинах
        
        Args:
            time1 (float): Перше значення в годинах
            time2 (float): Друге значення в годинах
            
        Returns:
            Dict[str, float]: Різниця в різних одиницях часу
        """
        diff_hours = abs(time2 - time1)
        
        return {
            'години': diff_hours,
            'хвилини': diff_hours * 60,
            'секунди': diff_hours * 3600,
            'дні': diff_hours / 24
        }
