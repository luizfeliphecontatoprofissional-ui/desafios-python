while True:
    try:
        print("=== INDICADOR DE FAIXA ETÁRIA ===\n")
        idade = int(input("Digite uma idade: "))
        if idade < 0:
            print("Não é possível alguém ter uma idade negativa. Tente novamente.")
        elif idade > 120:
            print("Digite uma idade real.")
        else:
            if idade <= 12:
                print(f"A idade: {idade}\nFaixa etária: Criança")
                break
            elif idade < 18:
                print(f"A idade: {idade}\nFaixa etária: Adolescente")
                break
            elif idade <= 64:
                print(f"A idade: {idade}\nFaixa etária: Adulto")
                break
            else:
                print(f"A idade: {idade}\nFaixa etária: Idoso")
                break
    except ValueError:
        print("Digite uma idade válida.")
