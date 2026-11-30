while True:
    try:
        entrada = input("Digite uma temperatura em graus Celsius: ").replace(",", ".")
        C = float(entrada)
        F = (9.0 / 5.0) * C + 32.0

        print(f"\nA temperatura é C°{C} e F°{F:.2f}")
        break
    except ValueError:
        print("Erro! Digite um valor númerico válido.")
