while True:
    try:
        num = input("Digite um numero: ")
        num = num.replace(",", ".")
        num = float(num)
        potenciação = num ** 2
        print(f"O valor de {num}² é {potenciação}")
        break
    except ValueError:
        print("Erro! Digite um valor númerico.")
