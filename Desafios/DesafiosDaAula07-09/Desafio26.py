# Desafio 26
frase = str(input('Digite uma frase')).strip().upper()
x = frase.count('A')
print('na sua frase apareceu {} Letras [A]'.format(x))
x1 = frase.find('A')
print('A primeira apareção dessa letra foi no caractere {}'.format(x1))
x2 = frase.rfind('A')
print('Ultima apricão de a letra [A] está no caractere {} '.format(x2))