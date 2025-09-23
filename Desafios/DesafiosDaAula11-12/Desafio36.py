# Desafio 36

# casa = float(input('Valor da casa para fazer o emprestimo '))
# salario = float(input('Valor do seu salário ')) / 100 * 30
# print('Lembrando que apenas 30% do seu salário será contado para esse empréstimo')
# ano = int(input('Quantos anos fará o emprestimo ')) * 12
# sal = salario * ano
# ca = sal - casa
# if sal == casa:
#     print('Apagamento aprovado com o valor e tempo certo')
# elif sal > casa:
#     print(f'Pagemento aprovado, valor ficou mais alto doque o tempo de emprestimo,\nVoltará R${ca} para sua conta')
# else:
#     print(f'Pagamento cancelado falta de dinheiro R$ {ca}, tempo de empréstimo muito curto, tente novamente')

# COREÇÃO 36

casa = float(input('Valor da casa: R$'))
salario = float(input('Valor do salário do comprador: R$'))
anos = int(input('Tempo em anos de financiamento? '))
prestacao = casa / (anos * 12)
minimo = salario * 30 / 100
print(f'Para pagar uma casa de R${casa:.2f} em {anos} anos', end='')
# TODO -> ((end='')) junta o print de baixo com o de cima
print(f' a prestação será de R${prestacao:.2f}')
if prestacao <= minimo:
    print('Empréstimo Aprovado')
else:
    print('Empréstimo Negado')