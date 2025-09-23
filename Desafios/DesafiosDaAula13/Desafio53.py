# Desafio 53
frase = str(input("Escreva uma frase, lhe direi se é polindromo =\t")).lower().strip()
palavras = frase.split()
junto = "".join(palavras)
inverso = ''

#  todo OUTRO JEITO DE FAZER SÓ COM FATIAMENTO E SEM REPETIÇÃO
#   INVERSO = JUNTO[::-1]

for letra in range(len(junto) - 1, -1, -1):
    inverso += junto[letra]
if junto == inverso:
    print('ela é uma polindroma')
else:
    print('Não é uma polindroma')