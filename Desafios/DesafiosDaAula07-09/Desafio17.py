# Desafio 17

import math
catetos = int(input('Comprimento do cateto oposto: '))
adj = int(input('Comprimento do cateto adjente: '))
s = catetos ** 2
ss = adj ** 2
print("a multiplicação dos catetos é de {} e {}".format(s, ss))
s5 = s + ss
print('Somando o valor dos catetos será de {}'.format(s5))
s2 = math.sqrt(s5)
print('Valor da raiz quadrada para encontrar o valor da hipotenusa é {}'.format(s2))
s4 = math.ceil(s2)
print('Aqui está o valor final dessa conta, que seria {}'.format(s4))

# Desafio 17 corrigido

import math
Co = float(input('Comprimento do cateto aposto: '))
Ca = float(input('Comprimento do cateto de adjente: '))
hi = math.hypot(Co, Ca)
print('A hipotenusa vai medir {:.2f}'.format(hi))
# todo (math.hypot) -> PARA CALCULAR A HIPOTENUSA
