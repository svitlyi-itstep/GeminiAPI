from google import genai # pip install google-genai
from PIL import ImageTk, Image # pip install pillow
from rules import rules_list # Файл rules.py
import tkinter as tk
from tkinter import scrolledtext
import json

# Словник для зберігання емоцій
emotionsImages = {}


'''
    Завантаження зображень для емоцій
    Всі зображення знаходяться у папці images
'''
def load_emotions():
    # Емоція normal
    img = Image.open("images/smile.png")
    img = img.resize((100, 100), Image.LANCZOS)
    emotionsImages["normal"] = ImageTk.PhotoImage(img)

    # Емоція interested
    img = Image.open("images/interested.png")
    img = img.resize((100, 100), Image.LANCZOS)
    emotionsImages["interested"] = ImageTk.PhotoImage(img)

    # Емоція sad
    img = Image.open("images/sad.png")
    img = img.resize((100, 100), Image.LANCZOS)
    emotionsImages["sad"] = ImageTk.PhotoImage(img)


'''
    Зміна активної емоції асистента
    emotion (str) — назва потрібної емоції
'''
def change_emotion(emotion):
    emotionLabel.config(image=emotionsImages.get(emotion))


'''
    Виведення повідомлення у ScrolledText
    text (str) — текст повідомлення
    tag (str) — назва тегу для форматування повідомлення
        (prompt або response)
'''
def print_message(text, tag="prompt"):
    responseText.configure(state="normal")
    responseText.insert(tk.END, text + "\n", tag)
    responseText.configure(state="disabled")
    responseText.see(tk.END)


'''
    Відправка запиту та виведення результату
    event — об'єкт події (не використовується, доданий для коректної
        роботи з bind)
'''
def onclick(event=None):
    # Отримуємо текстовий запит користувача
    user_prompt = promptEntry.get()
    # Якщо запит користувача порожній — завершуємо функцію
    if not user_prompt:
        return
    # Виводимо запит користувача у ScrolledText
    print_message(user_prompt, tag="prompt")
    # Очіщуємо поле для введення запиту
    promptEntry.delete(0, tk.END)
    # Формулюємо повний запит до штучного інтелекту
    prompt = (f"Оброби наступний запит від користувача:\n{user_prompt}\n"
              f"Але пам'ятай та обов'язково виконуй наступні правила:\n"
              f"{', '.join(rules_list)}\n"
              f"Поверни відповідь у форматі JSON з наступною структурою:"
              "{\"answer\": Відповідь для користувача, \"emotion\": Твоя емоція}"
              # Тут автоматично підвантажується перелік усіх емоцій V
              f"У поле emotion можна вказати такі значення: {emotionsImages.keys()}"
              )
    # Відправляємо запит та зберігаємо результат у змінну response
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )

    # Витягуємо текст відповіді (його буде надано у вигляді JSON)
    response_string = str(response.text)

    # Якщо JSON у відповіді відформатовано — прибираємо форматування
    if response_string.startswith("```json"):
        response_string = response_string[len("```json"):-len("```")]

    # Конвертуємо рядок JSON у словник та вивантажуємо потрібні дані
    response_json = json.loads(response_string)
    answer, emotion = response_json.get("answer"), response_json.get("emotion")

    # Виводимо відповідь ШІ у ScrolledText
    print_message(answer + "\n", tag="response")
    # Змінюємо активну емоцію на ту, яку повернув ШІ
    change_emotion(emotion)


# Завантаження клієнту Gemini
client = genai.Client()
# Створення вікна tkinter та встановлення заголовка
window = tk.Tk()
window.title("Візуальний асистент")
# Завантаження зображень емоцій
load_emotions()

# Поле для виведення емоцій
emotionLabel = tk.Label(text="")
change_emotion("normal")
emotionLabel.pack(side=tk.TOP, fill=tk.BOTH)

# Поле для виведення історії спількування з асистентом
responseText = scrolledtext.ScrolledText(height=10, width=50,state=tk.DISABLED,
                             wrap=tk.WORD)
responseText.pack(side=tk.TOP, fill=tk.BOTH)
# Додавання тегів для форматування тексту у ScrolledText
responseText.tag_config("prompt", foreground="green")
responseText.tag_config("response", foreground="gray")

# Кнопка для відправки запиту
sendBtn = tk.Button(text="Відправити", command=onclick)
sendBtn.pack(side=tk.BOTTOM, fill=tk.BOTH)

# Поле для введення запиту
promptEntry = tk.Entry(width=50)
promptEntry.pack(side=tk.BOTTOM, fill=tk.BOTH)
promptEntry.bind("<Return>", onclick)

# Основний цикл вікна
window.mainloop()

