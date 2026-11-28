# Урок 1. Мій перший асистент у консолі
import random

NAME = "Ємець"
STYLE = "дружній"

GREETINGS = [
    "Привіт-привіт! Мені приємно!",
    "Ось і ти! Без розмови було нудно.",
    "Вітаю! Допомога вже в дорозі.",
]
MOTIVATION = [
    "Кожен експерт колись був новачком. Ти вже на шляху!",
    "Помилка — це не провал, а підказка. Спробуй ще раз!",
    "Маленький крок щодня — і за місяць ти не впізнаєш себе.",
]
JOKES = [
    "Баг — це не помилка, а фішка!",
    "Чому програмісти люблять темну тему? Світло притягує баги!",
]
RESPONSE = {
    "привіт": GREETINGS,
    "мотив": MOTIVATION,
    "жарт": JOKES
}

def get_response(user_text):
    text = user_text.lower()


    if "привіт" in text:
       return random.choice(RESPONSE["привіт"])
    if "як справи" in text:
        return "Працюю без перерв. А в тебе як"
    if "мотив" in text:
       return random.choice(RESPONSE["мотив"])
    if "жарт" in text:
       return random.choice(RESPONSE["жарт"])
    return "Цього ще я не вмію, навчи мене!"


def main():
    print(f"{NAME}: Привіт! Я твій {STYLE} помічник.")
    print("(напиши «вихід», щоб завершити. Якщо щось потребуєш, напиши «допомога»)")
    while True:
        user_text = input("Ти: ").lower()

        if user_text == "вихід":
           print(f"{NAME}: Чао-какао")
           break

        if user_text == "допомога":
           print(f"{NAME}: Що треба?")
           continue
        print(f"{NAME}: {get_response(user_text)}")

if __name__ == "__main__":
    main()

#Кінець програми