from google import genai
from rich.console import  Console
from rich.markdown import Markdown
from colorama import just_fix_windows_console
from rules import rules_list
import user_data as user
import json

just_fix_windows_console()
console = Console()
client = genai.Client()

personality = user.get_user()
if not personality:
    personality = user.signup()

history = []
history_limit = 10
while True:
    # print(f"Історія повідомлень: {json.dumps(history)}")
    user_prompt = input(" > ")

    if user_prompt == "exit":
        break

    prompt = (f"Оброби наступний запит від користувача:\n{user_prompt}\n"
              f"Але пам'ятай та обов'язково виконуй наступні правила:\n"
              f"{'\n'.join(rules_list)}"
              f"Май на увазі, що користувача звуть {personality.get('name')}. "
              f"Називай його по імені, коли це буде доречно, але не сильно часто.\n"
              f"Історія попередніх повідомлень надана у наступному JSON:{json.dumps(history)}."
              )
    # print(prompt)
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    history.insert(0, {"prompt": user_prompt, "response":str(response.text)})
    history = history[:history_limit]
    console.print(Markdown(str(response.text)))