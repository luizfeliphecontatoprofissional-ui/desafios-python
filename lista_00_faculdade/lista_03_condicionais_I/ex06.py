while True:
    try:
        N = int(input("Digite um número inteiro: "))
        if N < 0:
            print(f"Valor de N é {N}: {N * -1}.")
        else:
            print(f"Valor de N é {N}: {N}.")
        break
    except ValueError:
        print("Digite um número inteiro válido.")