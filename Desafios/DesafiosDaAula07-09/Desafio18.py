# Desafio 18
import math
Co = float(input('Comprimento do cateto oposto: '))
Ca = float(input('Comprimento do cateto adjente: '))
Hipot = math.hypot(Co, Ca)
Hi = (Co / Hipot)
print('Valor do Seno será de: {:.3f}'.format(Hi))
Cos = (Ca / Hipot)
print('Valor do Cosseno será de: {:.3f}'.format(Cos))
Tan = (Hi / Cos)
print('valor da Tangente será de {:.3f}'.format(Tan))

# todo -> ESSE SCRIPT ESTÁ ERRADO POIS NÃO CONVERTI OS VALORES PARA RADIANOS

# Desafio 18 Corrigido

from math import radians, sin, cos, tan

# todo ->(From math import) -> inclui apenas os (Radians, sin, cos, tan) dentro do script (trás leveza ao codigo)

Ang = float(input('Qual é o angulo? '))
seno = sin(radians(Ang))
# todo -> (math.radians) -> Para converter o valor do angulo que seria (Graus) para Radianos

print('Seu SENO é de: {:.3f}'.format(seno))
coss = cos(radians(Ang))
print('Seu COSSENO é de {:.3}'.format(coss))
tann = tan(radians(Ang))
print('Sua TANGENTE É {:.3}'.format(tann))