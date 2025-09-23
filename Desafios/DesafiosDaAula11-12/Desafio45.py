# Desafio 45
import random
print("Escolhe:\n{1} para Papel\n{2} para Pedra\n{3} para Tesoura")
x = int(input("Digite: "))
if x == 1 or x == 2 or x == 3:
    xbot = random.randint(1, 3)
    if x == xbot:
       print("Empate")
    elif x == 1 and xbot == 2:
        print("Você Ganhou, Papel ganha da Pedra")
    elif x == 2 and xbot == 3:
        print("Você Ganhou, Pedra ganha da Tesoura")
    elif x == 3 and xbot == 1:
        print("Você Ganhou, Tesoura ganha do Papel")
    else:
        print("Você perdeu")
else:
    print("Número Invalido")