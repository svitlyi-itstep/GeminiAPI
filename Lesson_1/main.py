from google import genai
from rich.console import  Console
from rich.markdown import Markdown
from colorama import just_fix_windows_console
from rules import rules_list

just_fix_windows_console()
console = Console()
client = genai.Client()

while True:
    prompt = input(" > ")

    if prompt == "exit":
        break

    prompt = (f"Оброби наступний запит від користувача:\n{prompt}\n"
              f"Але пам'ятай та обов'язково виконуй наступні правила:\n"
              f"{'\n'.join(rules_list)}")

    # print(prompt)
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )

    console.print(Markdown(str(response.text)))
    # print(response.text)
