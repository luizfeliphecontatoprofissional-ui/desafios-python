while True:
    try:
        qtd_km = input("Digite a quantide de kms percorridos por um carro alugado: ").replace(",", ".")
        qtd_dia = int(input("Quantos dias esse carro foi alugado: "))
        qtd_km = float(qtd_km)

        calculo = (qtd_dia * 70 + qtd_km * 0.15)
        print(f"Valor a pagar: R${calculo:.2f}")
        break
    except ValueError:
        print("Digite um valor númerico válido nas entradas")
