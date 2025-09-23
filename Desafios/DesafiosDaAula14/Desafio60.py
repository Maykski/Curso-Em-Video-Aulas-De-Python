# 60 Desafio

x1 = int(input("Valores"))
i = x1 - 1

total = x1
print(f"{total}x")
while i != 0:
    print(f"{i}x")
    total = total * i
    i -= 1
print(f"{total}")
