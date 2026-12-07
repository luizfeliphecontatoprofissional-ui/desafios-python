while True:
    try:
        num1 = input("Digite o primeiro número: ").replace(",", ".")
        num2 = input("Digite o segundo número: ").replace(",", ".")
        num1 = float(num1)
        num2 = float(num2)

        soma = num1 + num2
        if soma < 20:
            print(f"Valor: {soma + 8}")
        else:
            print(f"Valor: {soma - 5}")
        break
    except ValueError:
        print("Digite valores válidos.")
