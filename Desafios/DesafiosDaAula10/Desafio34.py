# Desafio 34

sal = float(input('Qual é o seu salário? '))
if sal <= 1.25000:
   A = (15/100) * sal
   v1 = A + sal
   print(f'Seu aumento será de R${v1}')
if sal > 1.25000:
   B = (10/100) * sal
   v2 = B + sal
   print(f'Seu aumento será de R${v2}')

# OUTRO JEITO Q DA PARA FAZER

sal = float(input('Qual é o seu salário? '))
if sal <= 1250:
    novo = sal + (sal * 15 / 100)
else:
    novo = sal + (sal * 10 / 100)
print(f'seu salário de R${sal} para {novo}')