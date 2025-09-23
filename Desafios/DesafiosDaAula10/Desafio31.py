# DESAFIO 31
distancia = int(input('Digite em KM/H a distancia que você irá percorrer'))
p200 = distancia * 0.50
p201 = distancia * 0.45
if distancia < 201:
    print(f'Sua viagem é menor doque 200 km/h, então terá que pagar R${p200}')
else:
    print(f'Sua viagem é maior doque 200 km/h, terá um desconto de 5%, terá que pagar R${p201}')