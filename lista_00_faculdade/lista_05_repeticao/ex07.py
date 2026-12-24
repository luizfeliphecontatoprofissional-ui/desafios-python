while True:
    try:
        num = int(input("Digite um número inteiro para ver a tabuada: "))
        for i in range(1, 11):
            print(f"{num} X {i} = {num * i}")
        break
    except ValueError:
        print("Digite um número inteiro válido.")