while True:
    try:
        n = int(input("Digite um número inteiro não negativo: "))
        if n < 0:
            print("Digite um número igual ou maior que 0.")
        else:
            fatorial = 1
            for i in range(1, n + 1):
                fatorial *= i
            print(f"{n}! = {fatorial}")
            break
    except ValueError:
        print("Digite um número inteiro válido.")