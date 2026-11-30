while True:
    try:
        dolar = input("Digite a cotação do dólar atualmente: $").replace(",", ".")
        real = input("Digite a quantidade de reais disponíveis: R$").replace(",", ".")
        dolar = float(dolar)
        real = float(real)

        conversao = real / dolar
        print(f"O valor da conversão em em dólar (US$): ${conversao:.2f}")
        break
    except ValueError:
        print("Digite um valor númerico válido em ambas as entradas.")
    except ZeroDivisionError:
        print("Erro! A cotação do dólar não pode ser zero.")
