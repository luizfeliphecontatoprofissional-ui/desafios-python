while True:
    try:
        l = input("Digite a largura de um terreno retangular: ").replace(",",".")
        c = input("Digite o comprimento de um terreno retangular: ").replace(",", ".")
        l = float(l)
        c = float(c)

        m2 = l * c
        h = m2 / 10000
        print(f"\nÁrea em m²: {m2:.2f} m²")
        print(f"Área em hectare: {h:.4f} ha")
        break
    except ValueError:
        print("Insira valores válidos.")
