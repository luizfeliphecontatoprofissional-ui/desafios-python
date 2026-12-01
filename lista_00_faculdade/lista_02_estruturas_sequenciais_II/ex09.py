while True:
    try:
        distancia = input("Digite a distância de uma viagem(km): ").replace(",", ".")
        vel_media = input("Digite a velocidade média do veículo(km/h): ").replace(",", ".")
        distancia = float(distancia)
        vel_media = float(vel_media)

        tempo = distancia / vel_media
        print(f"O tempo estimado da viagem foi de {tempo:.2f} hora(s).")
        break
    except ValueError:
        print("Insira valores válidos.")
    except ZeroDivisionError:
        print("A velocidade média não pode ser zero.")