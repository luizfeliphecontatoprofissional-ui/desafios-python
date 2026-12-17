while True:
    try:
        print("=== CONVERSOR DE MEDIDAS ===")
        print("=== METROS PARA CM, MM OU KM ===\n")
        print("[1] - Centímetros")
        print("[2] - Milímetros")
        print("[3] - Quilômetros\n")

        escolha = int(input("Digite sua escolha: "))
        if escolha not in [1, 2, 3]:
            print("Escolha um número entre 1 a 3 para realizar a conversão.")
        else:
            m = float(input("Digite um valor em metros para conversão: ").replace(",", "."))

            if m < 0:
                print("Digite um valor maior.")
            elif escolha == 1:
                cm = m * 100
                print(f"Resultado final: {cm:.2f}cm")
                break
            elif escolha == 2:
                mm = m * 1000
                print(f"Resultado final: {mm:.2f}mm")
                break
            elif escolha == 3:
                km = m / 1000
                print(f"Resultado final: {km:.6f}km")
                break
    except ValueError:
        print("Insira valores válidos.")