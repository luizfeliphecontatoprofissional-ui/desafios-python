while True:
    try:
        valor = input("Digite um valor de depósito: R$ ").replace(",", ".")
        taxa = input("Digite a taxa de juros mensal: % ").replace(",",".")
        valor = float(valor)
        taxa = float(taxa) / 100

        rendimento = valor * taxa
        valor_total = valor + rendimento
        print(f"\nO rendimento foi de: R$ {rendimento:.2f} e o valor total foi de: R$ {valor_total:.2f}")
        break
    except ValueError:
        print("Insira valores válidos.")