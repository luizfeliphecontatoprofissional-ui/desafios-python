while True:
    try:
        litros_abastecidos = input("Digite o número de litros abastecidos: ").replace(",", ".")
        litros_abastecidos = float(litros_abastecidos)
        if litros_abastecidos <= 0:
            print("Digite uma quantidade válida de litros abastecidos.")
            continue

        print("1 == Alcool\n2 == Gasolina")
        tipo = int(input("Digite o tipo de combustível: "))
        if tipo != 2 and tipo != 1:
            print("Digite um tipo válido.")
            continue

        preco = input("Digite o preço do litro do combustível: ").replace(",", ".")
        preco = float(preco)
        if preco <= 0:
            print("Diga um preço válido.")
            continue

        valor_bruto = preco * litros_abastecidos

        if litros_abastecidos <= 20 and tipo == 1:
            desconto = 0.03 * valor_bruto
            print("Desconto de 3% por litro.")
        elif litros_abastecidos > 20 and tipo == 1:
            desconto = 0.05 * valor_bruto
            print("Desconto de 5% por litro.")
        elif litros_abastecidos <= 20 and tipo == 2:
            desconto = valor_bruto * 0.035
            print("Desconto de 3,5% por litro.")
        else:
            desconto = valor_bruto * 0.06
            print("Desconto de 6% por litro.")

        preco_final = valor_bruto - desconto
        print(f"Desconto: R$ {desconto:.2f}")
        print(f"Preço final: R$ {preco_final:.2f}")
        break
    except ValueError:
        print("Insira Valores válidos.")
