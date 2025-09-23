# Aula 9 Manipulando Texto
# todo -> TECNICA DO FATIAMENTO    = RANGE (ULTIMO VALOR NÃO ENTRA NA CONTAGEM)
#  .EX = FRASE = 'EU SEI VOAR' -> nessa string, irá ter indice de texto que são os conchetes
#  EX [E][U][ ][S][E][I][ ][V][O][A][R] cada indice tem um numeral começando sempre do ZERO até a ultima letra
#     0  1  2  3  4  5  6  7  8  9  10                frase[9] aparecerá a letra 'A'
#                                                     Frase[7:10] ele irá até o 9, ele irá excluir o 10, que seria o 'R'
#     .                                               Frase[0:11] ele consiguirá ler do 'E' até o 'R'.
#     .Frase[1:11:2] Ele irá pular 1 casinha e a segunda casinha irá contar por exemplo 'E'/' '/'E'/' '/'O'/'R'.
#     .Frase[:5] sempre quando não terá um valor inicial, sempre começará do ZERO
#     .Frase[3:] Ele fatiará até o ultimo numero do 3 até o 11
#     .Frase[4::3] Nesse caso, ele irá até o ultimo numero pulando 2 casas, e na terceira será o valor. EX '4' '7' '10'
#     .
#   ANÁLISE
#   len() = comprimento da frase -> 11 caracteres
#   frase.count('E')  = irá contar quantas letras 'E' tem na frase -> 2 | frase.count('E',0,2) = contagem com fatiamento
#   frase.find('OAR') = irá encontrar essa sequencia, e me mostrar o número que começou - > 8 | frase.find('CELULAR') ->
#   Celular não tem na nossa frase então ele retornará como -1 = não foi encontrado
#   'VOAR' in frase = existe a frase 'VOAR' dentro da frase?, irá retornar com um T = True (Operador)
#   .
#   Transformação
#   frase.replace('VOAR','CAIR') = Vai substituir o VOAR por CAIR, lembrando que ele trocaria todos os 'VOAR'
#   frase.upper() = Ficará em MAIUSCULAS, oque for maiusculo ele não mexe, apenas no minusculo
#   frase.lower() = Ficará em MINUSCULAS, Oque for minusculo ele não mexe, apenas no maiusculo
#   frase.capitalize() = joga tudo para minusculo menos a primeira letra, que ficará maiuscula Ex: Voar alto
#   frase.title() = irá ver todas as PALAVRAS, e colocará letra Maiuscula nas iniciais
#   .
#   EX [] [] [] [A] [p] [r] [n] [d] [a] [] [P] [y] [t] [h] [o] [n] [] []
#      0  1  2  3  4  5  6  7  8  9  10 11 12  13  14  15  16  17  18 19
#   frase.strip() = Remover todos os espaços inuteis no inicio e do fim da string espaço do meio continuará
#   frase.rstrip() = Removerá os espaços da direita (no final) da string
#   frase.lstrip() = Removerá os espaços da esquerda (no começo) da string
#   .
#   DIVISÃO
#   frase.split() = Cria uma lista de palavras dentro de uma cadeia de caracteres((ELIMINANDO OS ESPAÇOS DO MEIO))
#   EX [A] [p] [r] [n] [d] [a]  [P] [y] [t] [h] [o] [n] [D] [o] [J] [e] [i] [t] [o] [E] [Z]
#       0   1   2   3   4   5    0   1   2   3   4   5   0   1   0   1   2   3   4   0   1
#   .
#   Junção
#   '-'.join(frase = irá juntar novamente a cadeia dos caracteres e botará um traçinho (-) aonde tinha espaços vazios
#   EX [A] [p] [r] [n] [d] [a] [-] [P] [y] [t] [h] [o] [n] [-] [D] [o] [-] [J] [e] [i] [t] [o] [-] [E] [Z]
#       0   1   2   3   4   5   6   7   8   9  10  11  12  13  14  15  16  17  18  19  20  21  22  23  24
#  Dica
#  Print("""Texto grande, três (""") para printa textos que passam de uma linha aqui no pycharm,