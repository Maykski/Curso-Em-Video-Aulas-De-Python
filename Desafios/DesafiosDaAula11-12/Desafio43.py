# Desafio 43

peso = float(input("DIGITE SEU PESO"))
altura = float(input("Digite sua altura"))

x = peso/(altura * altura)

if x < 18.5:
    print("Abaixo do peso")
elif (x >= 18.5) and (x < 25):
    print(f"Peso ideal {x}")
elif (x >= 25) and (x < 30):
    print(f"SobrePeso {x}")
elif (x >= 30) and (x < 40):
    print(f"OBESIDADE {x}")
else:
    print(f'OBESIDADE MÓRBIDA {x}')