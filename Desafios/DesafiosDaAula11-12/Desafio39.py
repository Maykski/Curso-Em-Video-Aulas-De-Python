# DESAFIO 39
nn = int(input('Escrava sua idade '))
if nn < 18:
    b = (nn - 18) * 12
    print(f'Você ainda não tem idade suficiente falta {b} meses, para servi ao exercito brasileiro')
elif nn > 18:
    bb = (nn - 18) * 12
    print(f'Você tem que comparecer a uma junta militar o mais rapido possivel, você ultrapassou {bb} meses')
else:
    print('esse é seu ano de inscrição')