while True:
    try:
        num1 = int(input("Insira o primeiro número: "))
        num2 = int(input("Insira o segundo número: "))
        num3 = int(input("Insira o terceiro número: "))

        if num1 == num2 == num3:
            print(f"Os números: {num1}, {num2} e {num3} são iguais.")
        else:
            if num1 >= num2 and num1 >= num3:
                print(f"O primeiro número: {num1} é o maior número digitado.")
            elif num2 >= num1 and num2 >= num3:
                print(f"O segundo número: {num2} é o maior número digitado.")
            elif num3 >= num1 and num3 >= num2:
                print(f"O terceiro número: {num3} é o maior número digitado.")

            if num1 <= num2 and num1 <= num3:
                print(f"O primeiro número: {num1} é o menor número digitado.")
            elif num2 <= num1 and num2 <= num3:
                print(f"O segundo número: {num2} é o menor número digitado.")
            elif num3 <= num1 and num3 <= num2:
                print(f"O terceiro número: {num3} é o menor número digitado.")

        break
    except ValueError:
        print("Insira valores válidos")