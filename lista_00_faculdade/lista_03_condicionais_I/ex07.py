while True:
    try:
        num = int(input("Digite um número inteiro: "))
        if num >= 0:
            if num % 2 == 0:
                print(f"O número {num} é par.")
            else:
                print(f"O número {num} é impar.")
        else:
            num = num * -1
            print(f"Valor absoluto: {num}.")
        break
    except ValueError:
        print("Digite um valor válido.")