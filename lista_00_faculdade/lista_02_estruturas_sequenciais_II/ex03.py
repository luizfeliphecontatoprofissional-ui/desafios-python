while True:
    try:
        peso_kg = input("Digite o seu peso(kg): ").replace(",", ".")
        peso_kg = float(peso_kg)

        libra = peso_kg * 2.20462
        print(f"\nSeu peso em quilogramas: {peso_kg:.2f} kgs")
        print(f"Seu peso em libras: {libra:.2f} lbs")
        break
    except ValueError:
        print("Digite um valor válido.")
