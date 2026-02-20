import os
import json
filename = "user.json"

def signup():
    name = input("Як тебе звуть? ")
    age = int(input("Скільки тобі років? "))
    user = { "name": name, "age": age }
    with open(filename, "w", encoding="utf-8") as file:
        file.write(json.dumps(user))
    return user

def get_user():
    if os.path.exists(filename):
        # Якщо файл існує
        with open(filename, "r", encoding="utf-8") as file:
            return json.loads(file.read())
    # Якщо файлу не існує
    return None

user = get_user()

if not user:
    user = signup()

print(f"Привіт, {user.get('name')}! Тобі {user.get('age')} років.")
'''
    Переписати код, наданий вище.
    Додати перевірку на порожнє ім'я та/або вік: якщо після зчитування
    імені з файлу зміння порожня — попросити користувача ввести
    своє ім'я та зберігти його у файл.
'''