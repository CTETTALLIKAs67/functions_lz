def sum (number):
    i = 0
    while number != 0:    #в цикле с каждым проходом мы прибовляем одну цифру и уменьшаем данное число на 10
        i += number % 10
        number = number // 10
    return i

number = int(input("Введите число: "))
print("Сумма цифр в этом числе равна",sum(number))