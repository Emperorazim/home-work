def calculate_bmi():
    system = input("Система (1 — кг/м, 2 — фунты/дюймы): ")

    if system == "1":
        w = float(input("Вес (кг): "))
        h = float(input("Рост (м): "))
        bmi = w / h**2

    else:
        w = float(input("Вес (фунты): "))
        h = float(input("Рост (дюймы): "))
        bmi = 703 * w / h**2

    bmi = round(bmi, 1)
    print("\nВаш BMI:", bmi)

    if bmi < 18.5:
        print("Недостаточный вес")
    elif bmi < 25:
        print("Норма")
    elif bmi < 30:
        print("Избыточный вес")
    else:
        print("Ожирение")


# Запускаем функцию
calculate_bmi()