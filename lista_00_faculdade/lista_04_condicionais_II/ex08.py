dias = {
    1: "Domingo",
    2: "Segunda",
    3: "Terça",
    4: "Quarta",
    5: "Quinta",
    6: "Sexta",
    7: "Sábado"
}

while True:
    try:
        print("=== DIAS DA SEMANA ===\n")
        dia = int(input("Digite um número entre 1 a 7: "))

        if dia in dias:
            print(dias[dia])
            break
        else:
            print("Valor inválido.")
    except ValueError:
        print("Digite um valor válido.")