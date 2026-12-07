while True:
    try:
        num = input("Digite um valor: ").replace(',', '.')
        num = float(num)
        if num <= 90 and num >= 20:
            print(f"O numero: {num} está compreendido entre 20 e 90.")
        else:
            print(f"O número: {num} não está compreendido entre 20 e 90.")
        break
    except ValueError:
        print("Digite um valor válido.")