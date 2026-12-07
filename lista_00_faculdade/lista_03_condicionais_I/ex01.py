while True:
    try:
        num1 = input("Digite um valor: ").replace(",", ".")
        num2 = input("Digite outro valor: ").replace(",", ".")
        num1 = float(num1)
        num2 = float(num2)

        if num1 > num2:
            print(f"O primeiro número: {num1}, é maior que o segundo número: {num2}.")
        elif num2 > num1:
            print(f"O segundo número: {num2}, é maior que o primeiro número: {num1}.")
        else:
            print(f"Os números {num1} e {num2} são iguais.")
        break
    except ValueError:
        print("Digite números válidos.")
