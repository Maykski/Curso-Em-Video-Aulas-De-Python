# Desafio 51
frs = int(input("escreva o primeiro termo para fazer a pa\n"))
raz = int(input("Razao\n"))
ter = frs * 10
for c in range(frs, ter+1, raz):
    print(c)