# Estrutura de laço, repetição
# Laço de variavel de controle

# AULA 13
# todo PART 1 -----------------------------------------------------------------
# Ex -> FOR = Laço//
# C = Variavel contadora//
# IN = (no, em)//
# Range(1,10) = Intervalo(1 até 10):

# Prática
for c in range(0, 6):
    print("oi")

for c in range(80, 0, -1):
    print(c)
# -1 é para indicar quer vc quer q mostre de tras para frente

# for c in range(0, 9, 2):
# pula 1 casa e a segunda aparece
# 0, 2, 4, 6, 8...

n = int(input("Qlqr numero"))
for c in range(0, n+1):
    print(c)
# +1 para chegar no numero digitado no (n), pois o for ignora
# o ultimo digito

i = int(input("INICIO "))
f = int(input("Fim "))
p = int(input("Passo "))
for c in range(i, f+1, p):
    print(c)
# Inicio == inicio da repetiçao
# Fim == fim da repetiçao
# Passo = onde havera passo do inicio ao fim

s = 0
for c in range(0, 4):
    n = int(input("Valor: "))
    s += n
print(s)

# S += N -> é a mesma coisa doque S = S + N