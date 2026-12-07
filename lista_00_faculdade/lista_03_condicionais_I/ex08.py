while True:
    try:
        sal = input("Digite o salário atual de um funcionário: R$ ").replace(",", '.')
        sal = float(sal)

        if sal <= 0:
            print("Não é possível o salário ser negativo ou zero.")
        elif sal <= 1400:
            sal = sal * 1.15
            print(f"O percentual do aumento foi 15%.\nO salário agora é: R$ {sal:.2f}.")
            break
        elif sal <= 2000:
            sal = sal * 1.12
            print(f"O percentual do aumento foi 12%.\nO salário agora é: R$ {sal:.2f}.")
            break
        elif sal <= 3000:
            sal = sal * 1.10
            print(f"O percentual do aumento foi 10%.\nO salário agora é: R$ {sal:.2f}.")
            break
        elif sal <= 3800:
            sal = sal * 1.07
            print(f"O percentual do aumento foi 7%.\nO salário agora é: R$ {sal:.2f}.")
            break
        elif sal <= 5000:
            sal = sal * 1.04
            print(f"O percentual do aumento foi 4%.\nO salário agora é: R$ {sal:.2f}.")
            break
        else:
            print(f"O salário é R$ {sal}. Acima de R$5000. 0% de aumento.")
            break
    except ValueError:
        print("Digite um salário válido.")
