# DESAFIO 33 (NAO CONSEGUI FAZER
# numbers = int(input('Digite um numero'))
# number = int(input('Digite outro'))
# numbe = int(input('Para finalizar digite mais um'))
# if numbe < number < numbers:
#     print(f'A ordem ficou {numbe}, {number}, {numbers}')
#     if numbe < number >> numbers:
#         print(f'A ordem ficou {numbe}, {numbers}, {number}')
#         if numbe > number << numbers:
#             print(f'A ordem ficou {number}, {numbe}, {numbers}')


# DESSAFIO 33 CORRIGIDO
A = int(input('Qualquer digito'))
B = int(input('Qualquer digito'))
C = int(input('Qualquer digito'))
menor = A
if B < A and B < C:
    menor = B
if C < B and C < A:
    menor = C
maior = A
if B > A and B > C:
    maior = B
if C > A and C > B:
    maior = C
print(f'o maior é {maior}, e o menor é {menor}')
