# Desafio 11 da aula 7
Altura = float(input('Qual é a Altura de sua parede em Metros? '))
Largura = float(input('Agora me diz qual é a largura de sua parede? '))
a = Altura * Largura
t = a / 2
print('A area desse local é {}\nAgora irei mostrar quantos litros de tinta pintará essa area inteira {}'.format(a, t))
print('Lembrando que a tinta é 2m²')