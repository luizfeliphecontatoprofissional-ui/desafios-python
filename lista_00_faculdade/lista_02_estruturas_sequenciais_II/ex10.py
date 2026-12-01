while True:
    try:
        c = input("Digite o comprimento de uma caixa retangular: ").replace(",", ".")
        l = input("Digite a largura de uma caixa retangular: ").replace(",", ".")
        a = input("Digite a altura de uma caixa retangular: ").replace(",", ".")
        c = float(c)
        l = float(l)
        a = float(a)

        volume = c * l * a
        area = 2 * (c * l + c * a + l * a)
        print(f"\nO Volume foi de: {volume:.2f}\nÁrea total de sua superfície foi de: {area:.2f}")
        break
    except ValueError:
        print("Insira valores válidos.")
