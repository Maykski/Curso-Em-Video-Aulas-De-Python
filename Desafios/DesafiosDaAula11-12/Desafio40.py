# DESAFIO 40
n1 = float(input('Qual foi a sua nota do primeiro semestre'))
n2 = float(input('Qual foi sua nota do segundo semestre'))
ff = (n1 + n2) / 2
if ff > 7.0:
    print(f'Voce está passado sua media foi de {ff}')
elif ff < 5.0:
    print(f'SE FUDEU RODO TROXA, MEDIA RUIM {ff}')
else:
    print(f'Está de recuperação, {ff}')