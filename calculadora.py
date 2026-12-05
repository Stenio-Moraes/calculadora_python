
# CALCULADORA EM PYTHON

num1 = float(input("Digite o Primeiro Numero: "))
operacao = input("Digite a Operacao(+, -, /, *): ")
num2 = float(input("Digite o Segundo Numero: "))

# CALCULOS

if operacao == "+":
    resultado = num1 + num2

elif operacao == "-":
    resultado = num1 - num2

elif operacao == "*":
    resultado = num1 * num2

elif operacao == "/":
    if num2 != 0:
        resultado = num1 / num2
    else:
        print("Não é possível dividir por zero!")
        resultado = None

# ERROS
else:
    print("Operação inválida!")
    resultado = None
# RESULTADO
if resultado is not None:
    print("Resultado:", resultado)