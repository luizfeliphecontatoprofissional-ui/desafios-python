while True:
    try:
        n1 = int(input("Digite um numero inteiro: "))

        print(f"O seu numero foi: {n1}, seu antecessor é o: {n1-1} e o seu sucessor é o: {n1+1}")
        break
    except ValueError:
        print("Digite um número inteiro válido.")