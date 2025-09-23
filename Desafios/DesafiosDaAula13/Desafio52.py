# Desafio 52
s = 0
num = int(input("\tEscreva um number\t"))
for c in range(1, num + 1):
    if num % c == 0:
        print('\033[34m', end="")
        s += 1
    else:
        print('\033[m', end="")
    print(f" , {c}", end="")
if s == 2:
    print('\n\033[34m------>Esse número é primo\033[m\t')
else:
   print('\n\t------>Este numero não é primo\t')