while True:
    try:
        nome = input("Digite o nome do vendedor: ")
        sal_fix = input("Digite o seu salário fixo: R$").replace(",", ".")
        tot_ven = input("Digite a quantidade de vendas que ele realizou nesse mês(em dinheiro): R$").replace(",", ".")
        sal_fix = float(sal_fix)
        tot_ven = float(tot_ven)

        sal_tot = (tot_ven * 0.15) + sal_fix
        print(f"O vendedor {nome} vai receber R$ {sal_tot:.2f} no total.")
        break
    except ValueError:
        print("Digite um valor numérico válido nas entradas.")