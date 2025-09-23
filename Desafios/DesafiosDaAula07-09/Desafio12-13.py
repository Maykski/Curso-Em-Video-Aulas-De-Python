# Desafio 12/13, fazer uma produto q vale () ter 5% desconto / fazer um aumento no salario de () para 15% --------------

salario = float(input('Digite seu salario aqui:'))
produto = float(input('O produto que voce deseja quanto custa?'))
a = salario * 15 / 100
a1 = produto * 5 / 100
a2 = a + salario
a3 = a1 - produto
print('valor do produto teve um desconto de 5%, o valor dele agora sera de:{}'.format(a3))
print('parabéns você acaba de ganhar 15% de aumento cujo seu salario de {} para {}'.format(salario, a2))