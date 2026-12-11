while True:
    try:
        qtd_folhas = int(input("Digite a quantidade de páginas para fazer cópia: "))

        if qtd_folhas <= 0:
            print("Digite uma quantidade maior que zero.")
        elif qtd_folhas > 100:
            adicionais = qtd_folhas - 100
            preco_total = (100 * 0.25) + (adicionais * 0.20)
            print(f"O valor a ser pago R$ {preco_total:.2f}.")
            break
        else:
            valor_sem_adicionais = qtd_folhas * 0.25
            print(f"O valor a ser pago R$ {valor_sem_adicionais:.2f}.")
            break
    except ValueError:
        print("Digite uma quantidade de páginas válidas.")