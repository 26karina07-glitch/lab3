max1 = 0
max2 = 0
count = 0

num = int(input("Введіть число (0 - кінець вводу): "))
while num != 0:
    count += 1
    if num > max1:
        max2 = max1
        max1 = num
    elif num > max2:
        max2 = num
    num = int(input("Введіть число (0 - кінець вводу): "))
else:
    print("Друге за величиною число:", max2)
