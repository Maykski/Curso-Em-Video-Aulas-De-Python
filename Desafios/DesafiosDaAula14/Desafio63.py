# 63 desafio
n = int(input("Valor de N para a sequencia Fibonacci"))
t1 = 0
t2 = 1
print(f"{t1} -> {t2}", end='')
cont = 3
while cont <= n:
    t3 = t1 + t2
    print(f" -> {t3}", end='')
    t1 = t2
    t2 = t3
    cont += 1

print("\tEnd")