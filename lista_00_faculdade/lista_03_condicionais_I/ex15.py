while True:
    try:
        kg_morango = float(
            input("Digite a quantidade de morangos (em kg): ").replace(",", ".")
        )
        kg_maca = float(
            input("Digite a quantidade de maçãs (em kg): ").replace(",", ".")
        )

        if kg_morango < 0 or kg_maca < 0:
            print("Digite quantidades iguais ou maiores que zero.")
            continue

        preco_morango = 6.50 if kg_morango <= 5 else 6.20
        preco_maca = 3.80 if kg_maca <= 5 else 3.50

        subtotal = (kg_morango * preco_morango) + (kg_maca * preco_maca)
        peso_total = kg_morango + kg_maca

        if peso_total > 10 or subtotal > 50:
            valor_final = subtotal * 0.90
        else:
            valor_final = subtotal

        print(f"Valor a pagar: R$ {valor_final:.2f}")
        break
    except ValueError:
        print("Digite valores numéricos válidos.")