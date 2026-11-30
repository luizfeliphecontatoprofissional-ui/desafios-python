while True:
    try:
        capacidade = input("Digite a capacidade do tanque: ").replace(",", ".")
        abastecido = input("Digite a quantidade de litros abastecidos para encher o tanque: ").replace(",", ".")
        km_rodado = input("Digite a quilometragem percorrida desde a ultima abastecida: ").replace(",", ".")
        capacidade = float(capacidade)
        abastecido = float(abastecido)
        km_rodado = float(km_rodado)

        con_med = km_rodado / abastecido
        autonomia = (capacidade - abastecido) * con_med

        print(f"O consumo médio do veículo é de: {con_med:.2f} km/L")
        print(f"Com o tanque cheio, a autonomia total é de: {autonomia:.2f} km")
        break
    except ValueError:
        print("ERRO! Digite valores válidos nas entradas.")
    except ZeroDivisionError:
        print("ERRO! A quantidade de litros abastecidos não pode ser zero.")