# DESAFIO 29
from random import randint
velocidade = randint(20, 220)
sm = (- 80 + velocidade)
bh = sm * 7
if velocidade >= 80:
   
   print('''Você foi multado pelo excesso de velocidade, a velocidade maxima era 80 km/h\nVocê estava á {} km/h  A cada km/h ultrapassado  aumentará sua multa em R$7,00, então nesse caso você ultrapassou {} km/h a mais do limite \nSua multa foi de R${}'''.format(velocidade, sm, bh))

else:
    print('Parabens você não ultrapassou o limite de 80 km/hr\nVocê estava á {}'.format(velocidade))