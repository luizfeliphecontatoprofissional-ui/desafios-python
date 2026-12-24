soma = 0.0

while True:
    try:
        num = float(input("Digite um numero para somar (0 para encerrar): ").replace(",", "."))
        if num == 0:
            break
        else:
            soma += num
            print(f"{num} adicionado!")
    except ValueError:
        print("Digite um número válido.")

print(f"A soma total: {soma}")