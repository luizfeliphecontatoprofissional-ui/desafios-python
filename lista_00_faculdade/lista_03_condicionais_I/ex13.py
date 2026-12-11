while True:
    try:
        num1 = int(input("Digite o primeiro número inteiro: "))
        num2 = int(input("Digite o segundo número inteiro: "))
        num3 = int(input("Digite o terceiro número inteiro: "))

        if num1 == num2 == num3:
            print(f"Os valores: {num1}, {num2} e {num3} são iguais.")
            break
        elif num1 <= num2 and num1 <= num3:
            print(f"O primeiro número: {num1} é o menor.")
            break
        elif num2 <= num1 and num2 <= num3:
            print(f"O segundo número: {num2} é o menor.")
            break
        else:
            print(f"O terceiro número: {num3} é o menor.")
            break
    except ValueError:
        print("Insira números válidos.")
