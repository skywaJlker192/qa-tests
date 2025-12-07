# utils.py - Утилиты для работы с пользователями и данными

def validate_email(email):
    """Проверяет, валидный ли email.
    
    Возвращает True если валидный, иначе False
    """
    if not email or "@" not in email or "." not in email.split("@")[1]:
        return False
    return True


def calculate_age(birth_year):
    """Считает возраст по году рождения.
    
    Args:
        birth_year: год рождения (число)
    
    Returns:
        возраст (число) или None если некорректный год
    """
    current_year = 2025
    if birth_year < 1900 or birth_year > current_year:
        return None
    return current_year - birth_year


def filter_users_by_age(users, min_age, max_age):
    """Фильтрует пользователей по возрасту.
    
    Args:
        users: список словарей с пользователями
        min_age: минимальный возраст
        max_age: максимальный возраст
    
    Returns:
        список отфильтрованных пользователей
    """
    if min_age < 0 or max_age < 0 or min_age > max_age:
        return []
    
    result = []
    for user in users:
        if min_age <= user.get('age', 0) <= max_age:
            result.append(user)
    return result


def parse_user_data(name, email, age):
    """Парсит и валидирует данные пользователя.
    
    Args:
        name: имя (строка)
        email: email (строка)
        age: возраст (число)
    
    Returns:
        dict с данными если всё ок
    
    Raises:
        ValueError: если данные невалидные
    """
    if not name or len(name) < 2:
        raise ValueError("Имя должно быть минимум 2 символа")
    
    if not validate_email(email):
        raise ValueError("Некорректный email")
    
    if age < 0 or age > 150:
        raise ValueError("Некорректный возраст")
    
    return {
        'name': name,
        'email': email,
        'age': age
    }


def find_user_by_email(users, email):
    """Ищет пользователя по email.
    
    Args:
        users: список пользователей
        email: email для поиска
    
    Returns:
        словарь пользователя или None
    """
    if not email:
        return None
    
    for user in users:
        if user.get('email') == email:
            return user
    
    return None


def count_users_by_domain(users):
    """Считает количество пользователей по доменам email.
    
    Args:
        users: список пользователей
    
    Returns:
        словарь {домен: количество}
    """
    domains = {}
    for user in users:
        email = user.get('email', '')
        if '@' in email:
            domain = email.split('@')[1]
            domains[domain] = domains.get(domain, 0) + 1
    
    return domains
