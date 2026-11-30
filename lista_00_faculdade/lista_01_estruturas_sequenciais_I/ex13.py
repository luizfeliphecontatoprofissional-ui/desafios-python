while True:
    try:
        vb = int(input("Digite a quantidade de votos brancos que se teve em uma eleição: "))
        vn = int(input("Digite a quantidade de votos nulos que se teve em uma eleição: "))
        vv = int(input("Digite a quantidade de válidos que se teve em uma eleição: "))
        vt = vb + vn + vv

        brancos = (vb / vt) * 100
        nulos = (vn / vt) * 100
        validos = (vv / vt) * 100
        print(f"Total de eleitores: {vt}")
        print(f"Votos Brancos: {brancos:.2f}%")
        print(f"Votos Nulos: {nulos:.2f}%")
        print(f"Votos Válidos: {validos:.2f}%")
        break
    except ValueError:
        print("ERRO! Digite valores válidos nas entradas.")
    except ZeroDivisionError:
        print("ERRO! Não pode ser zero os votos totais.")