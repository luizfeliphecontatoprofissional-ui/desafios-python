while True:
    try:
        r = input("Digite o raio de uma circunferência: ").replace(",", ".")
        r = float(r)
        pi = 3.14159

        perimetro = (2 * pi * r)
        area = (r ** 2) * pi
        print(f"\nPerimetro: {perimetro:.2f}, Área: {area:.2f}")
        break
    except ValueError:
        print("Digite um valor de raio válido.")