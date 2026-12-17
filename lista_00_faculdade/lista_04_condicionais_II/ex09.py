from time import sleep
while True:
    try:
        print("=== MENU ===")
        print("[1] - Pizza")
        print("[2] - Hambúrguer")
        print('[3] - Salada')
        print("[4] - Sair")

        escolha = int(input("Digite sua escolha: "))
        if escolha not in [1, 2, 3, 4]:
            print("Escolha uma opção válida")
        else:
            if escolha == 1:
                print(f"Opção escolhida foi: {escolha}! Pizza chegando.")
            elif escolha == 2:
                print(f"Opção escolhida foi: {escolha}! Hambúrguer chegando.")
            elif escolha == 3:
                print(f"Opção escolhida foi: {escolha}! Salada chegando.")
            else:
                print("Saindo...")
                sleep(0.3)
            break
    except ValueError:
        print("Digite um valor válido")