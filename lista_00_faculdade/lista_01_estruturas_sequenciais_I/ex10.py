while True:
    try:
        val_tot = input("Digite o valor total das vendas do mês: R$ ").replace(",", ".")
        num_sap = int(input("Digite o número de pares de sapatos vendidos no mês: "))
        val_tot = float(val_tot)

        valor = (val_tot * 0.20) + (num_sap * 5)
        print(f"O salário do vendedor no mês foi de: {valor:.2f}")
        break
    except ValueError:
        print("Digite um valor numérico válido nas entradas.")