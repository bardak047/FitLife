from math import floor as fl

# Проект FitLife - MVP версия 1.0
print("Добрый день, уважаемый пользователь FitLife!")

WATER_PER_GK = 30
WATER_IN_L = 1000

# 1. Знакомство
user_name = input("Как вас зовут?\n- ")

while True:
    try:
        user_age = int(fl(float(input("Сколько вам лет? "
                                      "(Введите число):\n- "))))
    except ValueError:
        print("Ошибка: введите число.")
        continue

    if not 1 <= user_age <= 99:
        print("Возраст должен быть от 1 до 99.")
        continue

    break

# 2. Сбор данных
while True:
    try:
        user_weight = float(input("Сколько вы весите? (Пример: 50.45):\n- "))
    except ValueError:
        print("Ошибка: введите число.")
        continue

    if not 0 < user_weight <= 200:
        print("Вес должен быть больше 0 и не больше 200.")
        continue

    break

while True:
    try:
        user_height = float(input("Какой у вас рост? (Пример: 1.70):\n- "))
    except ValueError:
        print("Ошибка: введите число с точкой.")
        continue

    if not 0 < user_height <= 3:
        print("Рост должен быть больше 0 и не больше 3.")
        continue

    break

# 3. Логика расчётов
bmi = round(user_weight / (user_height ** 2), 1)

water_ml = user_weight * WATER_PER_GK
water_l = round(water_ml / WATER_IN_L, 1)

# 4. Вывод результата
print("\nПодводим итог:")
print(f"Имя: {user_name} ({user_age} лет)")
print(f"Ваш ИМТ: {bmi}")
print(f"Рекомендуемая норма потребления воды: {water_l} л. в день\n ")
print("Расчет окончен. Будьте здоровы!")
