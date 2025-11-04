import datetime

# Пользовательские исключения
class UserAlreadyExistsError(Exception):
    """Исключение, выбрасываемое при попытке добавить пользователя с уже существующим именем"""
    def __init__(self, username):
        self.username = username
        super().__init__(f"Пользователь с именем '{username}' уже существует")

class UserNotFoundError(Exception):
    """Исключение, выбрасываемое при попытке найти или удалить несуществующего пользователя"""
    def __init__(self, username):
        self.username = username
        super().__init__(f"Пользователь с именем '{username}' не найден")


class User:
    """Класс пользователя с атрибутами username, email и age"""
    
    def __init__(self, username: str, email: str, age: int):
        self.username = username
        self.email = email
        self.age = age
    
    def __str__(self):
        return f"Пользователь: {self.username}, Email: {self.email}, Возраст: {self.age}"


class UserManager:
    """Менеджер пользователей для добавления, удаления и поиска пользователей"""
    
    def __init__(self):
        self.users = {}  # Словарь для хранения пользователей (ключ - username)
    
    def add_user(self, user: User):
        """Добавляет пользователя в словарь"""
        if user.username in self.users:
            raise UserAlreadyExistsError(user.username)
        self.users[user.username] = user
        print(f"✅ Пользователь '{user.username}' успешно добавлен")
    
    def remove_user(self, username: str):
        """Удаляет пользователя из словаря"""
        if username not in self.users:
            raise UserNotFoundError(username)
        del self.users[username]
        print(f"✅ Пользователь '{username}' успешно удален")
    
    def find_user(self, username: str) -> User:
        """Возвращает пользователя по имени"""
        if username not in self.users:
            raise UserNotFoundError(username)
        return self.users[username]
    
    def list_users(self):
        """Выводит список всех пользователей"""
        if not self.users:
            print("📝 Список пользователей пуст")
            return
        
        print("\n📝 Список всех пользователей:")
        for user in self.users.values():
            print(f"  - {user}")
    
    def get_user_count(self):
        """Возвращает количество пользователей"""
        return len(self.users)


def print_timestamped_message(message):
    """Печатает сообщение с временной меткой"""
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{current_time}] {message}")


def main():
    """Основная функция для демонстрации работы системы"""
    user_manager = UserManager()
    
    print_timestamped_message("=" * 60)
    print_timestamped_message("🚀 ЗАПУСК СИСТЕМЫ УПРАВЛЕНИЯ ПОЛЬЗОВАТЕЛЯМИ")
    print_timestamped_message("=" * 60)
    
    # Создаем тестовых пользователей
    users_to_add = [
        User("ivan_petrov", "ivan@mail.ru", 25),
        User("anna_smirnova", "anna@yandex.ru", 30),
        User("alex_volkov", "alex@gmail.com", 22)
    ]
    
    # 1. Добавление пользователей
    print_timestamped_message("\n1. 📋 ДОБАВЛЕНИЕ ПОЛЬЗОВАТЕЛЕЙ:")
    print_timestamped_message("-" * 40)
    
    for user in users_to_add:
        try:
            user_manager.add_user(user)
            print_timestamped_message(f"Добавлен: {user.username}")
        except UserAlreadyExistsError as e:
            print_timestamped_message(f"❌ Ошибка при добавлении: {e}")
    
    user_manager.list_users()
    print_timestamped_message(f"Всего пользователей: {user_manager.get_user_count()}")
    
    # 2. Попытка добавить пользователя с существующим именем
    print_timestamped_message("\n2. ⚠️  ПОПЫТКА ДОБАВЛЕНИЯ ДУБЛИКАТА:")
    print_timestamped_message("-" * 45)
    
    try:
        duplicate_user = User("ivan_petrov", "ivan2@mail.ru", 28)
        user_manager.add_user(duplicate_user)
    except UserAlreadyExistsError as e:
        print_timestamped_message(f"❌ Поймано исключение: {e}")
    
    # 3. Поиск пользователей
    print_timestamped_message("\n3. 🔍 ПОИСК ПОЛЬЗОВАТЕЛЕЙ:")
    print_timestamped_message("-" * 30)
    
    search_usernames = ["anna_smirnova", "non_existent_user", "alex_volkov"]
    
    for username in search_usernames:
        try:
            user = user_manager.find_user(username)
            print_timestamped_message(f"✅ Найден пользователь: {user.username}")
        except UserNotFoundError as e:
            print_timestamped_message(f"❌ Поймано исключение: {e}")
    
    # 4. Удаление пользователей
    print_timestamped_message("\n4. 🗑️  УДАЛЕНИЕ ПОЛЬЗОВАТЕЛЕЙ:")
    print_timestamped_message("-" * 30)
    
    # Успешное удаление
    try:
        user_manager.remove_user("alex_volkov")
        print_timestamped_message("Удален: alex_volkov")
    except UserNotFoundError as e:
        print_timestamped_message(f"❌ Поймано исключение: {e}")
    
    # Попытка удалить несуществующего пользователя
    try:
        user_manager.remove_user("unknown_user")
    except UserNotFoundError as e:
        print_timestamped_message(f"❌ Поймано исключение: {e}")
    
    user_manager.list_users()
    print_timestamped_message(f"Пользователей после удаления: {user_manager.get_user_count()}")
    
    # 5. Дополнительные операции
    print_timestamped_message("\n5. 🔧 ДОПОЛНИТЕЛЬНЫЕ ОПЕРАЦИИ:")
    print_timestamped_message("-" * 35)
    
    # Добавление нового пользователя после удалений
    try:
        new_user = User("maria_ivanova", "maria@mail.ru", 35)
        user_manager.add_user(new_user)
        print_timestamped_message(f"Добавлен новый пользователь: {new_user.username}")
    except UserAlreadyExistsError as e:
        print_timestamped_message(f"❌ Ошибка при добавлении: {e}")
    
    # Поиск только что добавленного пользователя
    try:
        found_user = user_manager.find_user("maria_ivanova")
        print_timestamped_message(f"✅ Успешно найден: {found_user.username}")
    except UserNotFoundError as e:
        print_timestamped_message(f"❌ Поймано исключение: {e}")
    
    user_manager.list_users()
    print_timestamped_message(f"Итоговое количество пользователей: {user_manager.get_user_count()}")
    
    print_timestamped_message("\n" + "=" * 60)
    print_timestamped_message("🎯 ДЕМОНСТРАЦИЯ ЗАВЕРШЕНА УСПЕШНО!")
    print_timestamped_message("=" * 60)


def advanced_error_handling_demo():
    """Демонстрация расширенной обработки ошибок"""
    
    print_timestamped_message("\n" + "=" * 65)
    print_timestamped_message("🔄 РАСШИРЕННАЯ ДЕМОНСТРАЦИЯ ОБРАБОТКИ ОШИБОК")
    print_timestamped_message("=" * 65)
    
    manager = UserManager()
    
    # Сценарий с массовым добавлением пользователей
    test_users = [
        ("user1", "user1@test.com", 20),
        ("user2", "user2@test.com", 25),
        ("user1", "duplicate@test.com", 30),  # Дубликат
        ("user3", "user3@test.com", 35),
        ("user2", "another_duplicate@test.com", 40)  # Еще один дубликат
    ]
    
    print_timestamped_message("\n📦 МАССОВОЕ ДОБАВЛЕНИЕ ПОЛЬЗОВАТЕЛЕЙ:")
    successful_additions = 0
    failed_additions = 0
    
    for username, email, age in test_users:
        try:
            user = User(username, email, age)
            manager.add_user(user)
            successful_additions += 1
            print_timestamped_message(f"Успешно: {username}")
        except UserAlreadyExistsError as e:
            print_timestamped_message(f"⚠️  Не удалось добавить '{username}': {e}")
            failed_additions += 1
        except Exception as e:
            print_timestamped_message(f"❌ Неожиданная ошибка: {e}")
            failed_additions += 1
    
    print_timestamped_message(f"\n📊 РЕЗУЛЬТАТЫ МАССОВОГО ДОБАВЛЕНИЯ:")
    print_timestamped_message(f"✅ Успешно добавлено: {successful_additions}")
    print_timestamped_message(f"❌ Не удалось добавить: {failed_additions}")
    
    manager.list_users()
    print_timestamped_message(f"Финальное количество пользователей: {manager.get_user_count()}")


if __name__ == "__main__":
    main()
    advanced_error_handling_demo()