while True:
    try:
        print("=== ÁREA DE UM TRIÂNGULO ===")
        base = input("Digite quanto mede a base de um triângulo: ").replace(",", ".")
        altura = input("Digite quanto mede a altura de um triângulo: ").replace(",", ".")
        base = float(base)
        altura = float(altura)

        area = base * altura / 2
        print(f"A área do triângulo foi de: {area:.2f}")
        break
    except ValueError:
        print("Digite valores válidos.")
