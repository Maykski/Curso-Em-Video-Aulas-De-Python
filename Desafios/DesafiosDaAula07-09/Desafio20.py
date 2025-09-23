# Desafio 20 Corrigido
from random import shuffle
al1 = str(input('Nome de um time'))
al2 = str(input('Nome de um time'))
al3 = str(input('Nome de um time'))
lista = [al2, al1, al3]
shuffle(lista)

# todo - > shuffle = embaralhar, ordem aleatoria
print('O top 3 do brasileirão ficará assim')
print(lista)