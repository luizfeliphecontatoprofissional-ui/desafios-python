while True:
    try:
        num1 = float(input("Digite o primeiro lado de um triângulo: ").replace(",", "."))
        num2 = float(input("Digite o segundo lado de um triângulo: ").replace(",", "."))
        num3 = float(input("Digite o terceiro lado de um triângulo: ").replace(",", "."))

        if num1 > 0 and num2 > 0 and num3 > 0 and (num1 + num2 > num3) and (num1 + num3 > num2) and (num2 + num3 > num1):
            if num1 == num3 == num2:
                print("Os valores formam um triângulo equilátero.")
            elif num1 == num2 or num1 == num3 or num2 == num3:
                print("Os valores formam um triângulo isósceles.")
            else:
                print("Os valores formam um triângulo escaleno.")
            break
        else:
            print("Os valores NÃO formam um triângulo.")
            break
    except ValueError:
        print("Digite valores numéricos válidos.")
