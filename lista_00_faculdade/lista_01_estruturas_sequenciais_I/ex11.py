while True:
    try:
        sa = input("Digite quanto que você mede(m): ").replace(",", ".")
        ss = input("Digite quanto que mede sua sombra(m): ").replace(",", ".")
        sp = input("Digite quanto que mede a sombra do predio(m): ").replace(",", ".")
        sa = float(sa)
        ss = float(ss)
        sp = float(sp)

        altura = (sa * sp) / ss
        print(f"A altura calculada do predio é: {altura}m")
        break
    except ValueError:
        print("Digite um valor númerico válido nas entradas.")
    except ZeroDivisionError:
        print("ERRO! não pode ser zero a medição.")