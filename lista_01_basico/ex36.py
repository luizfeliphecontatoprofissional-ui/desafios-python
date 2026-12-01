# Calculadora básica

print("=== Calculadora ===")
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

print("Escolha a operação:")
print('[1] - Soma')
print('[2] - Subtração')
print('[3] - Multiplicação')
print('[4] - Divisão')

operação = input("Digite o número da operação desejada: ")

if operação == '1':
    resultado = num1 + num2
    print(f"Resultado da soma: {resultado}")
elif operação == '2':
    resultado = num1 - num2
    print(f"Resultado da subtração: {resultado}")
elif operação == '3':
    resultado = num1 * num2
    print(f"Resultado da multiplicação: {resultado}")
elif operação == '4':
    resultado = num1 / num2
    print(f"Resultado da divisão: {resultado}")
else:
    print("Digite um número válido.")
