# DESAFIO 28

from random import randint
bb = randint(0, 5)
chute = int(input('Escolha um numero de 0 á 5, e lhe direi se você acertou ou errou:'))
if chute == bb:
   print('Parabéns hoje é seu dia de sorte, você acertou o numero que é {}'.format(bb))
else:
   print('Você errou otario, numero era: {}'.format(bb))

# DESAFIO 28 CORRIGIDO

from random import randint
from time import sleep
bb = randint(0,5)
aa = int(input('Digite um valor entre 0 à 5: '))
print('Analisando sua resposta.. .. ..')
sleep(3)
if aa == bb:
    print('Parabens, você conseguiu acerta o numero sorteado')
else:
    print('Você errou, valor sorteado era {}'.format(bb))