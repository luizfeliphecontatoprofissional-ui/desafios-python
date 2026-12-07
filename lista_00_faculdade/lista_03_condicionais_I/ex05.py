while True:
    try:
        print('=== Divisivel por 2 e 7 ===')
        num = int(input("Digite um número inteiro: "))
        if num % 7 == 0 and num % 2 == 0:
            print(f"O número {num} é divisível por 2 e 7.")
        elif num % 7 == 0:
            print(f"O número {num} é divisível por 7.")
        elif num % 2 == 0:
            print(f"O número {num} é divisível por 2.")
        else:
            print(f"O número {num} não é divisível por nenhum dos dois números.")
        break
    except ValueError:
        print("Insira valores válidos.")