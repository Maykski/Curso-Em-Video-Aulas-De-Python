# DESAFIO 42
r1 = float(input('Digite um valor '))
r2 = float(input('Digite outro valor '))
r3 = float(input('Digite ultimo valor '))
maior = r1
if r2 > r3 and r2 > r1:
    maior = r2
if r3 > r1 and r3 > r2:
    maior = r3
if (r2 + r1 or r2 + r3) > maior:
    print('é um triangulo')
    if r1 == r2 or r1 == r3 or r2 == r3:
        print('Triangulo é isósceles, tem 2 lados iguais')
    elif r1 == r2 == r3:
        print('Triangulo é Equilátero, todos os lados iguais')
    else:
        print('Escaleno, todos lados são diferentes')