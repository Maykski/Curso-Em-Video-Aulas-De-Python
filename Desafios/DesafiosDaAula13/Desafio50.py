# Desafio 50
n = 0
for c in range(0, 7):
    n2 = int(input("Escreva um numero\t"))
    if n2 % 2 == 0:
        n += n2
        print("\nEste numero foi par, então somarei\n")
    else:
        print("\nSeu valor não foi par, então não somarei\n")
print(f"Valor somado entre 7 numeros foi de {n}")