# Desafio 58

from random import randint
s = 1
x = randint(1, 10000)
r = int(input("Escreva um numero e advinhe o qual eu pensei:  "))
while not x == r:
    if s == 5:
        dc = x * 0.90
        dc1 = x * 1.60
        print(f"DICA 1: o seu numero está entre {dc} à {dc1}")
    if s == 10:
        dc2 = x * 0.70
        dc3 = x * 1.20
        print(f"DICA 2: o seu numero está entre {dc2} à {dc3}")
    if x < r:
        print("Mais para baixo")
    elif x > r:
        print("Mais para cima")
    r = int(input("Você errou tente novamente:  "))
    s = s + 1
print(f"Você acertou em {s} Tentativas")