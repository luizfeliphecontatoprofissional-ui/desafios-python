while True:
    try:
        idade = int(input("Digite a idade da criança: "))

        if idade < 4 or idade > 10:
            print("Não possui turmas para essa idade.")
        elif idade >= 4 and idade <= 5:
            print(f"A criança possui {idade} anos. Ela será da turma A.")
        elif idade >= 6 and idade <= 8:
            print(f"A criança possui {idade} anos. Ela será da turma B.")
        elif idade >= 9 and idade <= 10:
            print(f"A criança possui {idade} anos. Ela será da turma C.")
        break
    except ValueError:
        print("Digite uma idade válida.")