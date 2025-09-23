# Desafio 19 

import random
al1 = str(input('Nome do primeiro aluno é?'))
al2 = str(input('Nome do segundo aluno é?'))
al3 = str(input('Nome do terceiro aluno é?'))
al4 = str(input('Nome do quarto aluno é?'))
print('Agora irei sortear um aluno dos nomes {}, {}, {}, {}'.format(al1, al2, al3, al4))
Srt = random.choice([al1, al2, al3, al4])

# todo -> (Random.Choices = escolher = um apenas das str) não esquecendo o []

print('O aluno sorteado foi {}'.format(Srt))


# Desafio 19 Corrigido

import random
qw = str(input('nome'))
qa = str(input('nome'))
qd = str(input('nome'))
qs = str(input('nome'))
lista = [qw, qa, qd, qs]

# todo ->TODA LISTA NO PYTHON FICA ENTRE [ ]

srt = random.choice(lista)
print('{}'.format(srt))