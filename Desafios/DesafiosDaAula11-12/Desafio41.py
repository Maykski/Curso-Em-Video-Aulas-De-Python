# DESAFIO 41                 
ano = int(input('Escreva seu ano de nascimento '))
ss = ano - 2024
if ss < -9:
    print('Sua categoria é MIRIM')
if ss < -9 or ss > -14:
    print('Sua categoria é INFANTIL')
elif ss < -14 or ss > -19:
    print('Sua categoria é JUNIOR')
elif ss == -20:
    print('Sua categoria é SÉNIOR')
else:
    print('Sua categoria é MASTER')