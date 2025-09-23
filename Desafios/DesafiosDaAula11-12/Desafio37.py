# Desafio 37 CORRIGIDO

numero = int(input('Escreve qualquer numero para converter-lo '))
convertor = int(input('''Escreva 1 para coverter-lo em Binario\nEscreva 2 para converter-lo em octal
# Escreva 3 para converter-lo em hexadecimal
# '''))
if convertor == 1:
    print('Seu número foi covertido para binário, ficará', bin(numero)[2:])
elif convertor == 2:
    print('Seu número foi covertido para octal', oct(numero)[2:])
elif convertor == 3:
    print('Seu número foi covertido para hexadecimal', hex(numero)[2:])
else:
    print('\033[31mERRO NENHUMA DAS OPÇÕES FOI MARCADA mERROR#323-11\033[m')