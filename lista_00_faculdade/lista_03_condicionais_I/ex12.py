while True:
    try:
        num = int(input("Digite um número inteiro(entre 0 e 9): "))

        if num > 9 or num < 0:
            print("Valor inválido.")
        elif num == 0:
            print("Zero.")
            break
        elif num == 1:
            print("Um.")
            break
        elif num == 2:
            print("Dois.")
            break
        elif num == 3:
            print("Três.")
            break
        elif num == 4:
            print("Quatro.")
            break
        elif num == 5:
            print("Cinco.")
            break
        elif num == 6:
            print("Seis.")
            break
        elif num == 7:
            print("Sete.")
            break
        elif num == 8:
            print("Oito.")
            break
        elif num == 9:
            print("Nove.")
            break
    except ValueError:
        print("Digite um valor válido.")