while True:
    try:
        compra = float(input("Digite o valor da compra: ").replace(",", "."))

        if compra <= 0:
            print("Digite um valor maior que zero.")
        else:
            if compra < 100:
                frete = 15.00
            elif compra <= 300:
                frete = 10.00
            else:
                frete = 0.00

            total = compra + frete
            print(f"Frete: R$ {frete:.2f}")
            print(f"Valor total a pagar: R$ {total:.2f}")
            break
    except ValueError:
        print("Digite um valor válido.")