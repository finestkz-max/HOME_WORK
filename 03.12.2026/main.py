weight = float(input("Введите ваш вес (кг): "))
height = float(input("Введите ваш рост (см): "))

height = height / 100

bmi = weight / (height ** 2)

print("Ваш ИМТ:", round(bmi, 2))

if bmi < 18.5:
    print("Недостаточная масса тела")

elif bmi < 25:
    print("Нормальная масса тела")

elif bmi < 30:
    print("Избыточная масса тела")

else:
    print("Ожирение")