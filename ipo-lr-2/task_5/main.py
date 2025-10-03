n = int(input("Введите количество минут с начала суток: "))
n = n % (24*60)
hours = n // 60
minutes = n % 60
print(hours, ":", minutes)