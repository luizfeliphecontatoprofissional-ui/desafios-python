while True:
    try:
        a = input("Digite a primeira nota de um aluno: ").replace(",", ".")
        b = input("Digite a segunda nota de um aluno: ").replace(",", ".")
        c = input("Digite a terceira nota de um aluno: ").replace(",", ".")
        a = float(a)
        b = float(b)
        c = float(c)

        media = (a * 2 + b * 3 + c * 5) / 10
        print(f"A média final desse aluno ficou: {media:.2f}")
        break
    except ValueError:
        print("Digite um valor númerico válido nas entradas.")