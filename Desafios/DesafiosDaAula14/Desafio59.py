# 59 Desafio

x1 = int(input("Valores"))
x2 = int(input("Valores"))
esc = 0
while esc != 5:
    print("\tMenu\t")
    print("[1] Para somar\n[2] Para multiplicar\n[3] Para mostrar o maior\n[4]Novos números\n[5] Parar por aqui")
    esc = int(input("\nDigite o numero da sua escolha: "))
    if esc == 1:
        ttl = x1 + x2
        print(f"\nResultado {ttl}")
    elif esc == 2:
        ttl = x1 * x2
        print(f"\nResultado {ttl}")
    elif esc == 3:
        if x1 > x2:
            print(f"\nO maior é {x1}")
        else:
            print(f"\nO maior é {x2}")
    elif esc == 4:
        x1 = int(input("\nNovos Valores"))
        x2 = int(input("\nNovos Valores"))
    print("Fim")