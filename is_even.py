def even (number):
    if number % 2 == 0:
        return True
    

number = int(input("Введите целое число: "))
if even (number):
    print("Ваше число является чётным")
else:
    print("Ваше число является нечётным")