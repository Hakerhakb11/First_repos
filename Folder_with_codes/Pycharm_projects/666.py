i = 0
q = 1
x = 0
while q <= 5:
    i += 1
    q = 1
    x += i
    for n in range (1, int((x) ** 0.5) + 1):
        if x % n == 0:
            q += 1
            if n != x // n:
                q += 1

print("Триугольное число по счёту: ", i)
print("Количество делителей", q)
print("Ответ", x)