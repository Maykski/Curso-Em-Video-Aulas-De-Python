# 61/62 DESAFIO
frs = int(input("escreva o primeiro termo para fazer a pa\n"))
raz = int(input("Razao\n"))
ter = frs * 10
term = frs
while term != 0:
    print(f"{frs}")
    frs += raz
    if term == 1:
        print("Quer aumentar ainda mais os termos? se sim digite quantos, se nao coloque 0")
        termadd = int(input("ADD DE TERMOS"))
        term += termadd
    term -= 1
print("End")