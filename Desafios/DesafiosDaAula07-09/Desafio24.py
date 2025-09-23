# Desafio 24

City = (str(input('Nome da sua cidade')))
ff = City.strip()
gd = ff.title()
print('agr iremos avaliar {}'.format(gd))
xx = str(gd.split())
SS = (xx.find('Santo'))
print('A sua cidade tem {} Santo(s)'.format(SS))

# Desafio 24 Corrigido
cid = str(input('Nome da sua cidade')).strip()
print(cid[:5].upper() == 'SANTO')

# todo ->> == Será lido como "IGUAL Á" -> apenas um = será lido como "RECEBE Á"