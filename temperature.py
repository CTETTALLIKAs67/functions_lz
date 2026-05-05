def temperature(temperature_C):
    return (temperature_C * 9 / 5) + 32 #формула перевода градосов Цельсия в градусы по Фаренгейту

temperature_C = float(input("Введите значение температурыв градусах Цельсия"))
print(temperature(temperature_C), " - этоже значение по Фаренгейту")