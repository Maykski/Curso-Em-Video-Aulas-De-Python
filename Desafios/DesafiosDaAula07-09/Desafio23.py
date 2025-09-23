# Desafio 23
import random
numero = int(input('Coloque um numero inicial'))
num = int(input('coloque outro numero final'))
a1 = str(random.randint(numero, num))
print('numero escolhido foi {}'.format(a1))
af = a1
print('milhar {}'.format((af[0:1])))
print('Centena {}'.format((af[1:2])))
print('decena {}'.format((af[2:3])))
print('unidade {}'.format((af[3:4])))

# Desafio 23 Corrigido

num = int(input('Digite um numero'))
u = num // 1 % 10
d = num // 10 % 10
c = num // 100 % 10
m = num // 1000 % 10
print('Unidade {}\nDecena {}\nCentena {}\nMilhar {}'.format(u, d, c, m))