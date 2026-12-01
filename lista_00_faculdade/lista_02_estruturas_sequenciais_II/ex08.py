while True:
    try:
        distancia = input("Digite a distância entre duas cidades(km): ").replace(",", ".")
        vel_media = input("Digite a velocidade média de um veículo(km/h): ").replace(",", ".")
        distancia = float(distancia)
        vel_media = float(vel_media)

        tempo = distancia / vel_media
        horas = int(tempo)
        min = round((tempo - horas) * 60)

        if min == 60:
            horas += 1
            min = 0

        print(f"O tempo estimado da viagem foi de {horas:.2f} hora(s) e {min:.1f} minuto(s).")
        break
    except ValueError:
        print("Insira valores válidos.")
    except ZeroDivisionError:
        print("A velocidade média não pode ser zero.")