# Desafio 30 (Não consegui)
valor = int(input('Digite qualquer valor'))
impar = valor + 2
par = valor + 2
if par > 1:
   print('valor é par')
else:
   print('ele é impar')

# DESAFIO 30 CORRIGIDO
num = int(input('Digite qualquer valor'))
if num % 2 == 0:
   print(f'ele é {num} e é Par')
else:
   print(f'ele é {num} e é Impar')