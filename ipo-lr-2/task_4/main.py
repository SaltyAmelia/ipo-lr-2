import math

x = int(input("Введите x: "))
y = int(input("Введите y: "))
z = int(input("Введите z: "))

f = abs(x**(y/x) - (y/x)**(1/3)) + (y - x)

print("f = ", f)