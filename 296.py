n = int(input("Введіть кількість карток (n): "))

total_sum = n * (n + 1) // 2  
entered_sum = 0

for i in range(n - 1):
    num = int(input("Введіть номер картки: "))
    entered_sum += num

missing = total_sum - entered_sum
print("Загублена картка має номер:", missing)


