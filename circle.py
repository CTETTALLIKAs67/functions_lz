import math

def area_length_circle(r):
    area = math.pi * (r ** 2) #формула для вычисления площади
    lenght = 2 * math.pi * r #формула для вычисления длинны окружности
    return area, lenght

radius = float(input("Введите радиуc:"))
area, lenght = area_length_circle(radius)
print ("Площадь вашего круга равна ", area)
print("Длина окружности равна", lenght)