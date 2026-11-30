while True:
    try:
        val_gas = input("Digite o valor gasto pelo cliente: R$ ").replace(",", ".")
        val_gas = float(val_gas)
        val_gor = val_gas * 0.10

        print(f"O valor da gorgeta foi: R$ {val_gor:.2f} e o valor total foi: R$ {val_gas + val_gor:.2f}")
        break
    except ValueError:
        print("Digite um valor numérico válido nas entradas.")