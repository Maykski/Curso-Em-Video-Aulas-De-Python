# Desafio 22 (Está errado, não consegui fazer)
#
# Nome = str(input('Qual é seu nome completo?:'))
# hj = Nome.split()
# hu = len(hj)
# mini = Nome.lower()
# print('Seu nome minusculo é: {}'.format(mini))
# maio = Nome.upper()
# print('Seu nome MAIUSCULO é: {}'.format(maio))
# print('Seu nome tem {} Caracteres'.format(hu))
# print(hj[0])


# Desafio 22 Corrigido

nome = str(input('Digite seu nome completo')).strip()
print('irei analisar-lo...  .. .. ... .. . . ...')
print('Senhor(a) {} seu nome minusculo é {}'.format(nome, nome.lower()))
print('Senhor(a) {}, seu nome maiusculo é {}'.format(nome, nome.upper()))
print('Seu nome {} tem no total de {} letras'.format(nome, len(nome)-nome.count(' ')))
print('Seu primeiro nome tem {} letras'.format(nome.find(' ')))
sep = nome.split()
print('Seu primeiro nome é {} e tem {} letras'.format((sep[0]), len(sep[0])))