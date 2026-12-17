while True:
    try:
        nota = float(input("Digite uma nota: ").replace(",", "."))

        if nota < 0 or nota > 10:
            print("Digite uma nota entre 0 e 10")
        else:
            if nota < 5:
                print(f"Sua nota foi: {nota:.2f}. Insuficiente.")
            elif nota < 7:
                print(f"Sua nota foi: {nota:.2f}. Regular.")
            elif nota < 9:
                print(f"Sua nota foi: {nota:.2f}. Bom.")
            else:
                print(f"Sua nota foi: {nota:.2f}. Excelente.")
            break
    except ValueError:
        print("Insira uma nota válida.")