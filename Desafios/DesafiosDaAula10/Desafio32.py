# DESAFIO 32
num = int(input('Escreva um ano qualquer'))
if num % 4 == 0:
    print('Seu ano é bissexto')
else:
    print('Seu ano, não é bissexto')

# DESAFIO 32 CORRIGIDO TODO -> and = e / or = ou.. / != = diferente / date.today().year = a data de hoje, apenas o ano

from datetime import date
num = int(input('Escreva um ano qualquer, caso queira saber, o ano que estamo nesse momente, digite 0'))
if num == 0:
   num = date.today().year
if num % 4 == 0 and num % 100 != 0 or num % 400 == 0:
   print('Seu ano é bissexto')
else:
   print('seu ano não é bissesxto')

# todo -> Anotações sobre a biblioteca TIME(pode ser usado para o passado até 01/01/1970 ou até 31/12/2038
#  .sleep() = Função de espera, ex: quero que o usuário espere determinados segundos para o programa analisar ou ler
#  .
#  .gmtime() = mostra o horario do exato momento que foi ativado,(ano,mês,dia,horas + 3 horas,minutos,segundos,quantos
#  dias falta para acabar o mês, quantos dias já passou no ano que o usuario está)
#  .
#  .strptime() = Função para facilitar a leitura com 2 digitos EX: strptime(69-99) o programa ira ler como 1969 á 1999
#  ou strptime(0-69) irá ler como 2000 á 2069