while True:
    try:
        nome = input("Digite o nome de um funcionário: ")
        hrs_tra = input("Digite seu números de horas trabalhadas: ").replace(",", ".")
        val_hr = input("Digite o valor que recebe por hora: ").replace(",", ".")
        hrs_tra = float(hrs_tra)
        val_hr = float(val_hr)

        sal = hrs_tra * val_hr
        print(f"O funcionário {nome} recebe {sal:.2f} de salário")
        break
    except ValueError:
        print("Digite um valor númerico válido nas entradas")