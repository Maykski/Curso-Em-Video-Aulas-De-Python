# AULA 11 CORES NO TERMINAL ((FIM DO PRIMEIRO MUNDO))

# ANSI = Padrão de Normalização Internacional, (Ele tem o (ESCAPE SEQUENCE)Funciona entre muitas coisas, mas usaremos
# para o terminal)
# (Contra barra = Escape sequence) Ex = \033[m -> Codigo da cor é a numeração
#
# ______________________________________________________________________________________________________________________
#       Style  Text  Back(BackGround)   |
#  \033[     ;     ;                 m  |   EX:    Style    Text   Back(BackGround)
#                                       |    \033[  0    ;   33  ;      44         m
#                                       | STYLE -> (0 = NENHUM[NONE])  (1 = NEGRITO[BOLD])  (4 = SUBLINHADO[UNDERLINE])
# ______________________________________| (7 =IRÁ INVERTER AS CONFIGURAÇÕES|oq foi pra letra vai para o fundo[NEGATIVE])

# TEXT->(sempre começa com{3})(30=Branco)(31=Vermelho)(32=Verde)(33=Amarelo)(34=Azul)(35=LILAS)(36=AzulOceano)(37=CINZA)
# Back->(SEMPRE COMEÇARÁ COM {4}) 40 ^    41 ^         42 ^      43  ^       44 ^     45 ^     46 ^           47 ^

# \033[m = Fundo PRETO letra CINZA (Padrão do terminal)

# \033[7:30m = Inverte a cor branca para preta, e a preta para a branca

# print('\033[1;40mOLÁ VIDA\033[m') = IRÁ TER A COR BRANCA ATÉ O FIM DA FRASE, E NÃO ATE O FIM DA LINHA NO TERMINAL

# Prática

print('\033[4;31;40mOlá, world!')
print('\033[7;31;44mAAAAAAABBA!!!!!')

b = 2
b1 = 55
print(f'Os valores são \033[34m{b}\033[m e \033[32m{b1}')

A = str(input('nome'))
b = '\033[7;30;45m'
bb = '\033[m'
print(f'ASASASASASA {b}{A}{bb}')

