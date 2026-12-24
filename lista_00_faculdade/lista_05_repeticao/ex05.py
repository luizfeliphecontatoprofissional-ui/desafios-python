while True:
    try:
        print("=== VERIFICAÇÃO DE NUMEROS PARES ===")
        num = int(input("Digite um numero inteiro: "))

        if num < 1:
            print("Digite um número maior ou igual a 1.")
            continue
        else:
            soma = 0
            for i in range(1, num + 1):
                if i % 2 == 0:
                    soma += 1
                    print(i)

        print(f"A quantidade de numeros pares: {soma}")
        break
    except ValueError:
        print("Digite um número inteiro válido.")
