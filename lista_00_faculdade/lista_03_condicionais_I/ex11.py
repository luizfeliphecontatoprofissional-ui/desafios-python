while True:
    try:
        compras = input("Digite o valor de uma compra: ").replace(",", ".")
        compras = float(compras)

        if compras <= 0:
            print("Digite um valor de compras maior.")
        elif compras < 200:
            cinco = compras * 0.05
            print(f"5% de desconto. Valor original: R$ {compras:.2f}")
            print(f"Desconto: R$ {cinco:.2f} (5%)")
            print(f"Após o desconto: R$ {compras - cinco:.2f}")
            break
        elif compras >= 200 and compras <= 499.99:
            dez = compras * 0.10
            print(f"10% de desconto. Valor original: R$ {compras:.2f}")
            print(f"Desconto: R$ {dez:.2f} (10%)")
            print(f"Após o desconto: R$ {compras - dez:.2f}")
            break
        elif compras >= 500:
            quinze = compras * 0.15
            print(f"15% de desconto. Valor original: R$ {compras:.2f}")
            print(f"Desconto: R$ {quinze:.2f} (15%)")
            print(f"Após o desconto: R$ {compras - quinze:.2f}")
            break
    except ValueError:
        print("Digite um valor válido.")