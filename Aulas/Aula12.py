# AULA 12 CONDIÇÕES ANINHADAS            -->>>>>>>>>
# aninhadas = colocar algo dentro de outro(encaixando)
# todo
#  Quando houver mais doque apenas 2 opções de CONDIÇÕES pode ser representada como:
#  (ELIF) = SIMPLIFICAÇÃO DE|ELSE + IF
# Exemplo
# carro = 4 
# moto = 2
# if carro < moto:
#    print('moto é maior')
# elif carro > moto:
#    print('Carro maior doque moto')
# else:
#    print('Carro é moto são iguais')
# todo-> para add 4 CONDIÇÕES É SÓ ACRECENTAR MAIS UM ('ELIF') [PODE USAR QUANTAS VEZES FOREM NESCESSARIAS]
#  --------------------------------->  Não consegue usar elif sem o if primeiro  <--------------------------------------
#  [Else] só pode ser usado 1 vez ou nenhuma

# PRÁTICA

nome = str(input('QUAL YOUR FIRST NAME')).capitalize().strip(' ')
if nome == 'Chaves':
    print('CHAVES É Mt BOM')
if nome == 'Mayrom':
    print('Mayrom é \033[;35mLegal\033[m')
elif nome == 'Maykom':
    print('Maykom é Show')
else:
    print('Você tem o nome de famoso')
print('Acabo')

from random import randint
lucky = randint(1, 30)
num = int(input('Escolha um número de 1 à 30: '))
if num == lucky:
    print(f'Parabéns você acertou, número escolhido foi {lucky} igual a sua resposta que foi {num}')
if num == lucky - 3 or num == lucky + 3:
    print(f'Bah foi por quase a resposta era {lucky} e você disse {num}')
elif num == lucky - 10 or num == lucky + 10:
    print(f'Foi longe valor era {lucky}')
else:
    print(f'tente novamente kkkkk por que a resposta era {lucky}')

nome = str(input('Qual nome')).capitalize()
if nome in 'Ana Morena Lucas Vaticano João Marcos Marquins Gustavo Luan Larissa Manuela Otavio Mayrom':
    print('Esse é nome de viado, que dá a bundinha por 23 horas e 59 minutos e 59 segundos por dia')