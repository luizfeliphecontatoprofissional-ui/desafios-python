while True:
    try:
        valor = input("Digite o valor de um produto: ").replace(",", ".")
        valor = float(valor)

        desconto = 0.25 * valor
        valor_final = valor - desconto
        print(f"\nO valor antes do desconto de: R$ {valor:.2f}")
        print(f"O valor do desconto de (25%): R$ {desconto:.2f}")
        print(f"O valor depois do desconto: R$ {valor_final:.2f}")
        break
    except ValueError:
        print("Digite um valor válido.")
