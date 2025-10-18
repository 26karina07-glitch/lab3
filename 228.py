while True:
    n = int(input("Введіть n(>0) щоб порахувати [n/n+1]: "))
    if n <=0:
        break
    total = 0
    for i in range(1, n + 1):
      total += i / (i + 1)
    print(round(total, 2))
