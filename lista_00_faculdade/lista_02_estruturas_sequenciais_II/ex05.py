while True:
    try:
        mb = input("Digite a o tamanho do arquivo em megabytes(MB): ").replace(",", ".")
        vel = input("Digite a velocidade da internet em Mbps: ").replace(",", ".")
        mb = float(mb)
        vel = float(vel)

        tamanho = mb * 8
        seg = tamanho / vel
        min = seg / 60
        print(f"\nTempo aproximado: {min:.2f} minutos.")
        break
    except ValueError:
        print("Digite valores númericos válidos.")
    except ZeroDivisionError:
        print("A velocidade da internet não pode ser zero.")