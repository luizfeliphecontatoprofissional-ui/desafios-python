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

# Resolução alternativa utilizando dicionário.
# Essa abordagem reduz a quantidade de condições e facilita
# a manutenção do código.
# A resolução com if/elif foi mantida como principal
# por ser o conteúdo estudado nesta lista.
#numeros = {
#    0: "Zero",
#    1: "Um",
#    2: "Dois",
#    3: "Três",
#    4: "Quatro",
#    5: "Cinco",
#    6: "Seis",
#    7: "Sete",
#    8: "Oito",
#    9: "Nove"
#}

#while True:
#    try:
#        num = int(input("Digite um número inteiro (entre 0 e 9): "))

#        if num in numeros:
#            print(numeros[num])
#            break
#        else:
#            print("Valor inválido.")

#    except ValueError:
#        print("Digite um valor válido.")
