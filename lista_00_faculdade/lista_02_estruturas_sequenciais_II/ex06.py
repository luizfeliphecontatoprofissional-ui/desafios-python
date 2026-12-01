while True:
    try:
        l = input("Digite o valor do lado do cubo: ").replace(",", ".")
        l = float(l)

        v = l ** 3
        areas = (l ** 2) * 6
        print(f"\nO Volume do cubo: {v:.2f}, Área Superficial: {areas:.2f}")
        break
    except ValueError:
        print("Digite valores válidos.")