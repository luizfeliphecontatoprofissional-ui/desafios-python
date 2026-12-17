while True:
    try:
        print("=== CALCULADORA DE IMC ===\n")
        peso = float(input("Digite o seu Peso(em kg): ").replace(",", "."))
        altura = float(input("Digite a sua altura(em m): ").replace(",", "."))

        if peso <= 0 or altura <= 0:
            print("Peso e altura devem ser maiores que zero.")
        else:
            IMC = peso / (altura ** 2)

            if IMC < 18.5:
                print(f"O seu IMC foi de: {IMC:.2f} isso é abaixo do peso.")
            elif IMC < 25:
                print(f"O seu IMC foi de: {IMC:.2f} isso é um peso normal.")
            elif IMC < 30:
                print(f"O seu IMC foi de: {IMC:.2f} isso é sobrepeso.")
            else:
                print(f"O seu IMC foi de: {IMC:.2f} isso é obesidade.")
            break
    except ValueError:
        print("Insira valores válidos.")
