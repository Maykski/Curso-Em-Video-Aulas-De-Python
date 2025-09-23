# AULA 7 OPERADORES ARITMÉTICOS: 

# (+)->Adição.. (-)->Subtração.. (*)->Multiplicação.. (/)->Divisão.. (**)->Potencia.. (//)->Divisão inteira
# (%)->Resto da Divisão
#                                   == -> É igual á quanto
# Exeplos { 5 (Qualquer Operador) 2 == (Resultado) }
# 5 ** 2 == (5²) -> 25 resultado.. 5 // 2 == 5|2 ->Resultado 2.. 5 % 2 5|2 ->Resultado 1
#                                            1|(2)                   (1)|2
#
# ORDEM DE PRECEDÊNCIA(PREFÊRENCIA)
#
# 1° -> ( )
# 2° -> ** (Função interna -> pow(), pow(4,3) == 64)
# 3° -> * , / , // , %
# 4° -> + , - (Binarias)
#                              DE ACORDO COM A ORDEM PRECEDÊNCIAL
# EXEMPLOS TEORICOS: 1° -> (5 + 3 * 2) == 11.. 2° -> (3 * 5 + 4 ** 2) == 31.. 3°-> 3 * ( 5 + 4 ) ** 2 == 243
#
#                                 PRATÍCA

print('Suave'*20)
nome = input('Seu nome é?')
print(f'Prazer te conhecer {nome:20}a')

# ({:20} espaçamento)
# ({:>20} espaçamento para direita com a varieavel(NOME)
# ({:<20} espaçamento para esquerda com a varieavel(NOME)
# ({:^20} espaçamento centralizado com a variavel(NOME)
# ({:=^20} espaçamento centralizado com a variavel(NOME), junto com 10 ->(=) na direita e esquerda, EX:(===Luh===))
n1 = int(input('Um valor: '))
n2 = int(input('outro valor: '))

# print('A soma será {}'.format(n1+n2))  # Sem uso de mais uma variavel, é para me dar o resultado (AGORA)
# Uso de mais uma variavel EX: (S = n1+n2) é usado pra quando eu quiser esse valor depois
s = n1+n2
d = n1/n2
m = n1*n2
di = n1//n2
e = n1**n2
rd = n1%n2
# print('A soma é {} \n a divisão é {:.3} \n a multipição é {}'.format(s, d, m), end=' ')
# (\n) é uma nova linha, serve para não fazer 50 prints diferentes
# (end='') ele não quebrara uma linha, contudo, ele juntará os 2 prints numa linha só
# {:.3}Aparecer apenas 3 casas decimais
# print('a divisão inteira é {} o potencial é {} e o resto da divisão é {}'.format(di, e, rd))