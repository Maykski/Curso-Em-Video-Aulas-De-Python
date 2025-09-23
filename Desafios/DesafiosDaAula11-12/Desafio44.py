# Desafio 44
print('Digite o valor do produto\n')
prod = float(input())
print('''Agora Seleciona o jeito do pagamento;
{1}À vista haverá 10% de desconto;
{2}À vista no cartão haverá 5% de desconto;
{3}Em até 2x no cartão preço normal;
{4}3x ou mais no cartão 20% de juros.''')
x = int(input())
if x == 1:
    y = 0.10 * prod
    y = prod - y
    print(f'Preço do produto é:{y}')
elif x == 2:
    y = 0.05 * prod
    y = prod - y
    print(f'Preço do produto é:{y}')
elif x == 3:
    print(f'Preço do produto é:{prod}')
elif x == 4:
    y = prod * 1.20
    print(f'Preço do produto é:{y}')
else:
    print('Algo deu errado, por favor digite outro numero')