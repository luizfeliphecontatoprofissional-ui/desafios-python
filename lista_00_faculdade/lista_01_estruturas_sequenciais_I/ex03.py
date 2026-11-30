while True:
    try:
        sal_min = input("Digite o salário mínimo atual: ").replace(",", ".")
        salario = input("Digite o seu salário atual: ").replace(",", ".")
        sal_min = float(sal_min)
        salario = float(salario)

        tot_sal = (salario / sal_min)
        print(f"Você recebe {tot_sal:.2f} salários mínimos.")
        break
    except ValueError:
        print("Digite um valor númerico válido em ambas as entradas.")
    except ZeroDivisionError:
        print("ERRO! o salário mínimo tem que ser maior que zero.")