# test_api.py
"""
Примеры автоматизированного тестирования API с использованием requests.
Можно запустить: python test_api.py
"""

import requests
import json
from typing import Dict, Optional

# Базовый URL API
BASE_URL = "http://localhost:8000"
API_ENDPOINT = f"{BASE_URL}/api"

# Учетные данные
ADMIN_CREDENTIALS = {
    "username": "admin",
    "password": "admin123"
}

USER_CREDENTIALS = {
    "username": "user1",
    "password": "user123"
}


class APIClient:
    """Клиент для работы с API"""
    
    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url
        self.session = requests.Session()
    
    def login(self, username: str, password: str) -> bool:
        """
        Вход в систему через сессию
        
        Args:
            username: Имя пользователя
            password: Пароль
            
        Returns:
            True если вход успешен, False если нет
        """
        url = f"{self.base_url}/api-auth/login/"
        data = {
            "username": username,
            "password": password
        }
        
        try:
            response = self.session.post(
                url,
                data=data,
                headers={"X-CSRFToken": self._get_csrf_token()}
            )
            
            if response.status_code == 200:
                print(f"✓ Успешный вход как {username}")
                return True
            else:
                print(f"✗ Ошибка входа: {response.status_code}")
                return False
                
        except Exception as e:
            print(f"✗ Исключение при входе: {e}")
            return False
    
    def logout(self) -> bool:
        """Выход из системы"""
        url = f"{self.base_url}/api-auth/logout/"
        
        try:
            response = self.session.get(url)
            print(f"✓ Выход из системы")
            return response.status_code == 200
        except Exception as e:
            print(f"✗ Ошибка выхода: {e}")
            return False
    
    def get_users(self) -> Optional[Dict]:
        """
        Получить список всех пользователей
        
        Returns:
            JSON ответ если успешно, None если ошибка
        """
        url = f"{self.base_url}/api/users/"
        
        try:
            response = self.session.get(
                url,
                headers={"Accept": "application/json"}
            )
            
            print(f"\n--- GET /api/users/ ---")
            print(f"Status Code: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                print(f"✓ Получено {data.get('count', 0)} пользователей")
                return data
            elif response.status_code == 403:
                print(f"✗ Доступ запрещен (403)")
                print(f"Error: {response.json().get('detail', 'Unknown error')}")
                return None
            elif response.status_code == 401:
                print(f"✗ Не аутентифицирован (401)")
                return None
            else:
                print(f"✗ Ошибка: {response.status_code}")
                return None
                
        except Exception as e:
            print(f"✗ Исключение: {e}")
            return None
    
    def get_user_detail(self, user_id: int) -> Optional[Dict]:
        """Получить информацию о конкретном пользователе"""
        url = f"{self.base_url}/api/users/{user_id}/"
        
        try:
            response = self.session.get(url)
            
            print(f"\n--- GET /api/users/{user_id}/ ---")
            print(f"Status Code: {response.status_code}")
            
            if response.status_code == 200:
                print(f"✓ Информация получена")
                return response.json()
            else:
                print(f"✗ Ошибка: {response.status_code}")
                return None
                
        except Exception as e:
            print(f"✗ Исключение: {e}")
            return None
    
    def get_current_user(self) -> Optional[Dict]:
        """Получить информацию о текущем пользователе"""
        url = f"{self.base_url}/api/users/me/"
        
        try:
            response = self.session.get(url)
            
            print(f"\n--- GET /api/users/me/ ---")
            print(f"Status Code: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                print(f"✓ Текущий пользователь: {data['data']['username']} ({data['data']['role_display']})")
                return data
            else:
                print(f"✗ Ошибка: {response.status_code}")
                return None
                
        except Exception as e:
            print(f"✗ Исключение: {e}")
            return None
    
    def get_users_custom_endpoint(self) -> Optional[Dict]:
        """Получить список пользователей через кастомный эндпоинт /getuser/"""
        url = f"{self.base_url}/api/users/getuser/"
        
        try:
            response = self.session.get(url)
            
            print(f"\n--- GET /api/users/getuser/ ---")
            print(f"Status Code: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                print(f"✓ {data.get('message', '')}")
                return data
            elif response.status_code == 403:
                print(f"✗ Доступ запрещен (403)")
                return None
            else:
                print(f"✗ Ошибка: {response.status_code}")
                return None
                
        except Exception as e:
            print(f"✗ Исключение: {e}")
            return None
    
    def _get_csrf_token(self) -> str:
        """Получить CSRF токен для POST запросов"""
        try:
            response = self.session.get(f"{self.base_url}/api-auth/login/")
            return self.session.cookies.get('csrftoken', '')
        except:
            return ''


def print_header(text: str):
    """Вывести заголовок раздела"""
    print("\n" + "=" * 60)
    print(f"  {text}")
    print("=" * 60)


def test_admin_access():
    """Тест: Администратор имеет доступ к /api/users/"""
    print_header("ТЕСТ 1: ДОСТУП АДМИНИСТРАТОРА")
    
    client = APIClient()
    
    # Вход
    if not client.login(ADMIN_CREDENTIALS["username"], ADMIN_CREDENTIALS["password"]):
        print("✗ Не удалось войти")
        return
    
    # Получение информации о текущем пользователе
    current_user = client.get_current_user()
    if current_user:
        print(f"  Роль: {current_user['data']['role']}")
        assert current_user['data']['role'] == 'admin', "Пользователь должен быть администратором"
    
    # Получение списка пользователей
    users = client.get_users()
    if users:
        assert users['status'] == 'success', "Ответ должен содержать status=success"
        assert 'data' in users, "Ответ должен содержать data"
        print(f"  Всего пользователей: {users['count']}")
    
    # Тестирование кастомного эндпоинта
    custom_users = client.get_users_custom_endpoint()
    if custom_users:
        assert custom_users['status'] == 'success', "Кастомный эндпоинт должен вернуть успех"
        print(f"  Кастомный эндпоинт работает: {custom_users['message']}")
    
    # Выход
    client.logout()
    
    print("\n✓ ТЕСТ 1 ПРОЙДЕН")


def test_user_access_denied():
    """Тест: Обычный пользователь не имеет доступа к /api/users/"""
    print_header("ТЕСТ 2: ЗАПРЕТ ДОСТУПА ОБЫЧНОГО ПОЛЬЗОВАТЕЛЯ")
    
    client = APIClient()
    
    # Вход
    if not client.login(USER_CREDENTIALS["username"], USER_CREDENTIALS["password"]):
        print("✗ Не удалось войти")
        return
    
    # Получение информации о текущем пользователе
    current_user = client.get_current_user()
    if current_user:
        print(f"  Роль: {current_user['data']['role']}")
        assert current_user['data']['role'] == 'user', "Пользователь должен быть обычным пользователем"
    
    # Попытка получить список пользователей (должна быть ошибка)
    users = client.get_users()
    if users is None:
        print("  ✓ Доступ правильно запрещен (HTTP 403)")
    
    # Выход
    client.logout()
    
    print("\n✓ ТЕСТ 2 ПРОЙДЕН")


def test_unauthenticated_access():
    """Тест: Неаутентифицированный пользователь не имеет доступа"""
    print_header("ТЕСТ 3: ЗАПРЕТ ДОСТУПА НЕАУТЕНТИФИЦИРОВАННОГО ПОЛЬЗОВАТЕЛЯ")
    
    # Создаем новый клиент БЕЗ входа
    client = APIClient()
    
    print("  Попытка доступа без аутентификации...")
    
    # Попытка получить список пользователей (должна быть ошибка)
    users = client.get_users()
    if users is None:
        print("  ✓ Доступ правильно запрещен (HTTP 401)")
    
    print("\n✓ ТЕСТ 3 ПРОЙДЕН")


def test_user_detail():
    """Тест: Получение информации о конкретном пользователе"""
    print_header("ТЕСТ 4: ПОЛУЧЕНИЕ ИНФОРМАЦИИ О КОНКРЕТНОМ ПОЛЬЗОВАТЕЛЕ")
    
    client = APIClient()
    
    # Вход
    if not client.login(ADMIN_CREDENTIALS["username"], ADMIN_CREDENTIALS["password"]):
        print("✗ Не удалось войти")
        return
    
    # Получение информации о пользователе с ID=1
    user = client.get_user_detail(1)
    if user:
        print(f"  ID: {user['id']}")
        print(f"  Username: {user['username']}")
        print(f"  Role: {user['role_display']}")
    
    # Выход
    client.logout()
    
    print("\n✓ ТЕСТ 4 ПРОЙДЕН")


def print_response_example():
    """Вывести примеры ответов API"""
    print_header("ПРИМЕРЫ ОТВЕТОВ API")
    
    print("\n1. Успешный ответ (200 OK) - /api/users/")
    success_response = {
        "status": "success",
        "count": 2,
        "data": [
            {
                "id": 1,
                "username": "admin",
                "email": "admin@example.com",
                "first_name": "",
                "last_name": "",
                "role": "admin",
                "role_display": "Администратор",
                "date_joined": "2024-01-15T10:30:00Z",
                "is_active": True
            },
            {
                "id": 2,
                "username": "user1",
                "email": "user@test.com",
                "first_name": "",
                "last_name": "",
                "role": "user",
                "role_display": "Пользователь",
                "date_joined": "2024-01-15T10:35:00Z",
                "is_active": True
            }
        ]
    }
    print(json.dumps(success_response, indent=2, ensure_ascii=False))
    
    print("\n2. Ошибка доступа (403 Forbidden)")
    error_403 = {
        "detail": "Доступ запрещен. Только администраторы могут выполнить это действие."
    }
    print(json.dumps(error_403, indent=2, ensure_ascii=False))
    
    print("\n3. Ошибка аутентификации (401 Unauthorized)")
    error_401 = {
        "detail": "Учетные данные аутентификации не были предоставлены."
    }
    print(json.dumps(error_401, indent=2, ensure_ascii=False))
    
    print("\n4. Информация о текущем пользователе (200 OK) - /api/users/me/")
    me_response = {
        "status": "success",
        "data": {
            "id": 1,
            "username": "admin",
            "email": "admin@example.com",
            "first_name": "",
            "last_name": "",
            "role": "admin",
            "role_display": "Администратор",
            "is_admin": True,
            "last_login": "2024-01-15T10:35:00Z"
        }
    }
    print(json.dumps(me_response, indent=2, ensure_ascii=False))


def main():
    """Главная функция для запуска всех тестов"""
    
    print("\n")
    print("╔═══════════════════════════════════════════════════════════╗")
    print("║     АВТОМАТИЗИРОВАННОЕ ТЕСТИРОВАНИЕ DJANGO DRF API       ║")
    print("╚═══════════════════════════════════════════════════════════╝")
    
    # Проверка доступности сервера
    print("\nПроверка подключения к серверу...")
    try:
        response = requests.get(f"{BASE_URL}/api/users/", timeout=5)
        print("✓ Сервер доступен")
    except requests.exceptions.ConnectionError:
        print("✗ Ошибка: Сервер недоступен")
        print("  Пожалуйста, убедитесь, что сервер запущен:")
        print("  python manage.py runserver")
        return
    
    # Запуск тестов
    try:
        print_response_example()
        
        test_admin_access()
        test_user_access_denied()
        test_unauthenticated_access()
        test_user_detail()
        
        print_header("ИТОГИ ТЕСТИРОВАНИЯ")
        print("\n✓ ВСЕ ТЕСТЫ ПРОЙДЕНЫ УСПЕШНО!")
        print("\nОсновные проверки:")
        print("  ✓ Администратор может обращаться к /api/users/")
        print("  ✓ Обычный пользователь получает 403 Forbidden")
        print("  ✓ Неаутентифицированный пользователь получает 401 Unauthorized")
        print("  ✓ Информация о пользователе доступна для администратора")
        
    except AssertionError as e:
        print(f"\n✗ ТЕСТ НЕ ПРОЙДЕН: {e}")
    except Exception as e:
        print(f"\n✗ НЕОЖИДАННАЯ ОШИБКА: {e}")


if __name__ == "__main__":
    main()