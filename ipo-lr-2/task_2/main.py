n = int(input("Введите количество школьников: "))
k = int(input("Введите количество яблок: "))
apples_students = k // n
results = k % n
print("Каждому школьнику достанется: ", apples_students, "яблок(а)")
print("В корзинке останется: ", results, "яблок(а)")
