import random

print("به بازی حدس عدد خوش آمدید!")

number = random.randint(1, 100)
attempts = 0

while True:
    guess = input("عدد مورد نظرت بین ۱ تا ۱۰۰ رو حدس بزن: ")

    if not guess.isdigit():
        print("لطفاً فقط یک عدد وارد کن.")
        continue

    guess = int(guess)
    attempts += 1

    if guess == number:
        print(f"آفرین! درست حدس زدی! تعداد تلاش‌هات: {attempts}")
        break
    elif guess < number:
        print("عدد بزرگ‌تری امتحان کن.")
    else:
        print("عدد کوچیک‌تری امتحان کن.")