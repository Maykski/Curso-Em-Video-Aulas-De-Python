# Todo -> AULA 10 CODIÇOES SIMPLES / COMPOSTAS

#  .SIMPLES SERIA APENAS O USO DO (IF), COMPOSTO SERIA O USO DE (ELSE E IF) JUNTOS
#  .If = Se acontecer, EX If car.left():, será a parte true, se ocorrer a dobra para o lado esquerdo
#  .else: = se não, EX ELSE car.right(), será a parte false, se ocorrer de dobrar para direita
#  .EX
#  .tempo = int(input('Quantos anos seu carro tem'))
#  .if tempo <=3:     ->[AVISO IMPORTANTE] NUNCA SE ESQUECER DOS DOIS PONTINHOS(:)
#  .   print('Seu carro é novo')
#  .else:            ->[AVISO IMPORTANTE] NUNCA SE ESQUECER DOS DOIS PONTINHOS(:)
#  .  print('Seu carro é idoso')
#  .print('Fim')
#  .
#  . CODIÇÃO SIMPLIFICADA EXEMPLO
#  .tempo = int(input('Quantos anos tem seu veiculo?')
#  .print('carro novo'if tempo<=3 else'carro velho')
#  .
#  . ---------------------------------------PRATICA---------------------------------------------------------------------
# nome = str(input('Qual seu nome de usuario?')).strip().capitalize()
# if nome == 'Maykom':
#    print('Maykom? que nome lindo')
# else:
#    print('Bom dia, você mesmo {} :'.format(nome.upper()))

# nota = float(input('Qual sua nota estudantil?'))
# nota2 = float(input('Qual foi sua segunda nota estudantil?'))
# md = (nota + nota2)/2
# if md >= 7.0:
#     print('Estudou muito {} de média'.format(md))
# else:
#    print('Melhore {} '.format(md))

# todo ->  < = (MENOR QUE) > = (MAIOR QUE)

# todo -> Anotações sobre a biblioteca TIME(pode ser usado para o passado até 01/01/1970 ou até 31/12/2038
#  .sleep() = Função de espera, ex: quero que o usuário espere determinados segundos para o programa analisar ou ler
#  .
#  .gmtime() = mostra o horario do exato momento que foi ativado,(ano,mês,dia,horas + 3 horas,minutos,segundos,quantos
#  dias falta para acabar o mês, quantos dias já passou no ano que o usuario está)
#  .
#  .strptime() = Função para facilitar a leitura com 2 digitos EX: strptime(69-99) o programa ira ler como 1969 á 1999
#  ou strptime(0-69) irá ler como 2000 á 2069