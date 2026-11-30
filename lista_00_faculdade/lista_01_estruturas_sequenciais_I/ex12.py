while True:
    try:
        num1 = int(input("Digite o primeiro número inteiro: "))
        num2 = int(input("Digite o segundo número inteiro: "))
        print(f"Antes da troca o primeiro valor era: {num1} e o segundo valor: {num2}")

        troca = num1
        num1 = num2
        num2 = troca

        print(f"Depois da troca o primeiro valor virou: {num1} e o segundo valor: {num2}")
        break
    except ValueError:
        print("ERRO! digite um número inteiro válido.")