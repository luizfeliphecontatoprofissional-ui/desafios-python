while True:
    try:
        num = int(input("Digite um número inteiro: "))
        if num < 0:
            print(f"Valor absoluto de {num}: {num * -1}.")
        else:
            print(f"Valor absoluto de {num}: {num}.")
        break
    except ValueError:
        print("Digite um número inteiro válido.")
