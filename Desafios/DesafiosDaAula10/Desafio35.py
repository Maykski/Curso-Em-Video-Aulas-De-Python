# Desafio 35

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
else:
    print('Não é um triangulo')

# Desafio 35 corigido

r1 = float(input('Escreva um segmento '))
r2 = float(input('Escreva outro segmento '))
r3 = float(input('Digite o ultimo segmento '))
if r1 < r2 + r3 and r2 < r1 + r3 and r3 < r1 + r2:
   print('Os segmentos formam um triangulo')
else:
   print('Os segmentos não formam um triangulo')